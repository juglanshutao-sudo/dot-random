from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p807-clahe'
rng=np.random.default_rng(807);N=48;cases=[]
for i in range(36):
 grid=[2,4][i%2];factor=[2,4,8][(i//2)%3];a=(rng.integers(0,256,(N,N)) if i%3==0 else np.clip(np.round(rng.normal(70+4*i,3+(i%8)*6,(N,N))),0,255)).astype(int);cases.append(dict(a=a.ravel().tolist(),grid=grid,factor=factor))
# Two controlled flat/noisy fields to expose noise gain and clipped mass.
cases.append(dict(a=[120]*2304,grid=4,factor=2));cases.append(dict(a=rng.integers(115,126,(N,N)).ravel().tolist(),grid=4,factor=2))
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./core.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>({c:M.clahe(x.a,x.grid,x.factor),g:M.globalEq(x.a)}))))"],input=json.dumps(cases),text=True,cwd=p))
pixels=0;err=0
for x,z in zip(cases,out):
 a=np.array(x['a']).reshape(N,N);grid=x['grid'];size=N//grid;limit=math.ceil(x['factor']*size**2/256);look=np.zeros((grid,grid,256));globalcdf=np.bincount(a.ravel(),minlength=256).cumsum();expected=np.floor(255*globalcdf[a]/a.size+.5+1e-12).astype(int);assert np.array_equal(expected.ravel(),z['g'])
 for iy in range(grid):
  for ix in range(grid):
   h=np.bincount(a[iy*size:(iy+1)*size,ix*size:(ix+1)*size].ravel(),minlength=256);red=np.minimum(h,limit);rem=size**2-int(red.sum())
   # Water fill by one complete increment of all available buckets; fractional final increment at equal quantiles.
   while rem:
    elig=np.flatnonzero(red<limit)
    if rem>=len(elig): red[elig]+=1;rem-=len(elig)
    else:
     idx=((np.arange(rem)*2+1)*len(elig)//(2*rem));red[elig[idx]]+=1;rem=0
   assert red.sum()==size**2 and red.max()<=limit and np.array_equal(red,z['c']['tiles'][iy*grid+ix]['red'])
   look[iy,ix]=red.cumsum()*255/size**2
 centers=(np.arange(grid)+.5)*size-.5;yy,xx=np.mgrid[:N,:N];pts=np.stack((np.clip(yy,centers[0],centers[-1]),np.clip(xx,centers[0],centers[-1]),a),axis=-1)
 oracle=RegularGridInterpolator((centers,centers,np.arange(256)),look)(pts)
 expect=np.floor(oracle+.5+1e-10).astype(int);actual=np.array(z['c']['output']).reshape(N,N);err=max(err,int(np.max(np.abs(expect-actual))));assert np.array_equal(expect,actual);pixels+=a.size
# Independent actual compared noise amplification for flat input and narrow noise.
global_noisy=np.array(out[-1]['g']);global_clean=np.array(out[-2]['g']);local_noisy=np.array(out[-1]['c']['output']);local_clean=np.array(out[-2]['c']['output']);rg=float(np.sqrt(np.mean((global_noisy-global_clean)**2)));rl=float(np.sqrt(np.mean((local_noisy-local_clean)**2)));assert rl>0 and rg>rl
print(len(cases),pixels,'new synthetic full-field SciPy multilinear oracle and exact clipped histogram checks; max pixel deviation',err,'flat-noise RMSE global/local',rg,rl)
# UI selectors checked below after author interface freeze.
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errors=[];remote=[];t.on('pageerror',lambda e:errors.append(str(e)));t.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for sel,val in [('shape','flat'),('noise','15'),('grid','4'),('factor','2')]:
   t.locator('#'+sel).select_option(val)
  assert t.locator('canvas').count()==4 and t.locator('#metrics tr').count()==3
  # Actual canvas pixels from fresh selected controls: independent 32-bit LCG synthetic field, global CDF.
  seed=807;src=[]
  for i in range(N*N):
   seed=(seed*1664525+1013904223)&0xffffffff
   noise=math.floor(15*(seed/2**32*2-1)+.5)
   src.append(112+noise)
  hist=np.bincount(src,minlength=256).cumsum();gg=np.floor(255*hist[np.array(src)]/len(src)+.5+1e-12).astype(int)
  samples=[0,17,48,95,333,1143,1700,2303]
  actual=t.evaluate("(ii)=>ii.map(i=>{let x=i%48*5+2,y=Math.floor(i/48)*5+2;return ['src','global'].map(id=>document.getElementById(id).getContext('2d').getImageData(x,y,1,1).data[0])})",samples)
  assert actual==[[src[i],int(gg[i])] for i in samples],actual
  t.locator('#factor').select_option('8');assert '8×' not in t.locator('#cap').inner_text() # actual grid stays 4
  assert t.locator('#metrics tr').count()==3
  assert not errors and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print('actual offline dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
