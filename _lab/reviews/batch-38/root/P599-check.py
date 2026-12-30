from pathlib import Path
import sys,json,gzip,hashlib,os,numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p599-catmull-parameter'
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().strip();data=json.loads(raw)
mx=0;gap=0;total=0
for d in data:
 pts=np.array(d['p']);a=d['a'];n=d['n'];mxdev=mxover=mxsample=0.;actualover=0
 for i,row in enumerate(d['rows']):
  A,B,C,D=pts[i:i+4];h1,h2,h3=np.linalg.norm(np.diff(pts[i:i+4],axis=0),axis=1)**a
  t1=h2*((B-A)/h1-(C-A)/(h1+h2)+(C-B)/h2);t2=h2*((C-B)/h2-(D-B)/(h2+h3)+(D-C)/h3)
  co=np.stack([B,t1,3*(C-B)-2*t1-t2,2*(B-C)+t1+t2]);u=np.linspace(0,1,513)
  def f(x):return np.polynomial.polynomial.polyval(x,co).T
  dense=f(u);coarse=f(np.linspace(0,1,n+1));mx=max(mx,np.max(np.abs(dense-row['dense'])),np.max(np.abs(coarse-row['coarse'])));assert np.max(np.abs(dense-row['dense']))<2e-10
  V=C-B;ls=V@V;s=(dense-B)@V/ls;mxdev=max(mxdev,np.linalg.norm(dense-B-np.clip(s,0,1)[:,None]*V,axis=1).max());mxover=max(mxover,np.maximum.reduce([np.zeros(len(s)),-s,s-1]).max()*np.sqrt(ls))
  seg=np.minimum(n-1,np.floor(u*n).astype(int));w=(u*n-seg)[:,None];err=np.linalg.norm(dense-(coarse[seg]*(1-w)+coarse[seg+1]*w),axis=1);mxsample=max(mxsample,err.max())
  # Exact cubic projected extrema independently located from quadratic derivative.
  coeff=co@V/ls;coeff[0]-=B@V/ls
  z=[0.,1.]+[float(x.real) for x in np.roots([3*coeff[3],2*coeff[2],coeff[1]]) if abs(x.imag)<1e-10 and 0<x.real<1]
  s=np.polynomial.polynomial.polyval(z,coeff);actualover=max(actualover,max(0.,-s.min(),s.max()-1)*np.sqrt(ls));total+=len(dense)
 for x,y in [(mxdev,d['maxDev']),(mxover,d['maxOver']),(mxsample,d['maxSample'])]:assert abs(x-y)<2e-10, (d['name'],d['a'],d['n'],x,y,abs(x-y))
 gap=max(gap,actualover-mxover);assert actualover+1e-10>=mxover
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#set').select_option('1');assert '重新' in t.locator('#status').inner_text();t.locator('#run').click();assert '0.302516' in t.locator('#metrics').inner_text();assert t.locator('#plot path').count()>2;assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived cases',total,'sampled points; independent Hermite coefficient and exact cubic projected extrema, max position diff',mx,'exact vs sampled projection overrun gap',gap,'dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
