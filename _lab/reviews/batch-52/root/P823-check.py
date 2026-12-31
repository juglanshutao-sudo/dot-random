from pathlib import Path
import sys,os,json,math,subprocess,hashlib
import numpy as np
from scipy.ndimage import convolve,convolve1d
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p823-sharpen'
rng=np.random.default_rng(823);cases=[]
for i in range(64):
 n=[7,16,29,40][i%4];v=rng.normal(128,5+(i%7)*12,(n,n));gain=[.05,.2,1.,1.5,2.5][i%5];cases.append(dict(n=n,a=v.ravel().tolist(),gain=gain))
# Independent step and flat fields: sharpening must leave DC unchanged, but noise amplification can worsen.
n=40;step=np.tile(np.r_[np.ones(20)*65,np.ones(20)*190],(40,1));noisy=np.ones((n,n))*128+rng.normal(0,20,(n,n))
cases.extend([dict(n=n,a=step.ravel().tolist(),gain=2),dict(n=n,a=noisy.ravel().tolist(),gain=2),dict(n=n,a=[128.]*1600,gain=2)])
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./core.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>({u:M.sharp(x.a,x.n,'unsharp',x.gain),l:M.sharp(x.a,x.n,'lap',x.gain)}))))"],input=json.dumps(cases),text=True,cwd=p))
maxerr=0;pixels=0;worse=0;ker=np.array([1,4,6,4,1])/16;h=np.array([[0,1,0],[1,0,1],[0,1,0]])/4
for x,r in zip(cases,out):
 n=x['n'];a=np.array(x['a']).reshape(n,n);g=x['gain'];un=a+g*(a-convolve1d(convolve1d(a,ker,axis=0,mode='nearest'),ker,axis=1,mode='nearest'));lap=a+g*(a-convolve(a,h,mode='nearest'));maxerr=max(maxerr,float(np.abs(un.ravel()-r['u']).max()),float(np.abs(lap.ravel()-r['l']).max()));assert maxerr<1e-9
 pixels+=2*a.size
r0=float(np.std(noisy));ru=float(np.std(out[-2]['u']));rl=float(np.std(out[-2]['l']));assert ru>r0 and rl>r0 and np.allclose(out[-1]['u'],128) and np.allclose(out[-1]['l'],128)
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True,accept_downloads=True);t=C.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  # actual controls and exported data, then independent oracle + all rendered pixel samples.
  for sel in ['type','noise','gain','seed']:
   loc=t.locator('#'+sel);opts=loc.locator('option').all();loc.select_option(opts[-1].get_attribute('value') or opts[-1].inner_text())
  with t.expect_download() as d:t.locator('#export').click()
  v=json.loads(Path(d.value.path()).read_text());assert v['seed']==int(t.locator('#seed').input_value());n=v['n'];a=np.array(v['input']).reshape(n,n);g=v['gain'];u=a+g*(a-convolve1d(convolve1d(a,ker,axis=0,mode='nearest'),ker,axis=1,mode='nearest'));l=a+g*(a-convolve(a,h,mode='nearest'))
  assert np.allclose(u.ravel(),v['u'],atol=1e-9) and np.allclose(l.ravel(),v['l'],atol=1e-9)
  for id,arr in [('u',u),('l',l)]:
   rgb=t.locator('#'+id).evaluate('(el)=>Array.from(el.getContext("2d").getImageData(0,0,el.width,el.height).data)')[::4];assert np.array_equal(np.floor(np.clip(arr.ravel(),0,255)+.5).astype(int),rgb)
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),pixels,'fresh full-field independent SciPy separable convolution & four-neighbor Laplacian, max deviation',maxerr,'flat noise SD input/USM/Laplacian',r0,ru,rl,'actual exported data+rendered pixels dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
