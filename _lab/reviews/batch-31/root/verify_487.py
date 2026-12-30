from pathlib import Path
import sys,os,hashlib,json,math
import numpy as np
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4];p=next(r.glob('p487-*'));data=json.loads((p/'evidence/raw.json').read_text())
fields={'ramp':lambda x,y:.1+.4*x+.4*y,'wave':lambda x,y:.5+.5*np.sin(2*np.pi*x)*np.cos(2*np.pi*y),'sharp':lambda x,y:.5+.5*np.tanh(35*(x+.37*y-.7)),'spot':lambda x,y:np.exp(-120*((x-.48)**2+(y-.57)**2)),'high':lambda x,y:.5+.5*np.cos(10*np.pi*x)*np.sin(8*np.pi*y),'stripe':lambda x,y:(1+np.cos(6*np.pi*(x+.5*y)))/2}
grid=(np.arange(96)+.5)/96;xx,yy=np.meshgrid(grid,grid);mx=0;counts=[0,0,0]
def herm(a,b,da,db,t):
 return (1+2*t)*(1-t)**2*a+t*(1-t)**2*da+t*t*(3-2*t)*b+t*t*(t-1)*db
for d in data:
 n=d['n'];f=fields[d['id']];s=np.linspace(0,1,n);xs,ys=np.meshgrid(s,s);g=f(xs,ys);assert np.max(abs(g.flatten()-d['samples']))<1e-12
 x=xx*(n-1);y=yy*(n-1);i=np.floor(x).astype(int);j=np.floor(y).astype(int);u=x-i;v=y-j
 def get(I,J):return g[np.clip(J,0,n-1),np.clip(I,0,n-1)]
 a,b,c,e=get(i,j),get(i+1,j),get(i,j+1),get(i+1,j+1)
 lo=np.minimum(np.minimum(a,b),np.minimum(c,e));hi=np.maximum(np.maximum(a,b),np.maximum(c,e));truth=f(xx,yy)
 lin=(1-u)*(1-v)*a+u*(1-v)*b+(1-u)*v*c+u*v*e
 # Hermite basis from endpoint values and centered derivatives. First interpolate y
 # at four neighboring columns, then x; author implementation uses x then y.
 def ycol(I):
  a=get(I,j);b=get(I,j+1);da=(b-get(I,j-1))/2;db=(get(I,j+2)-a)/2
  return herm(a,b,da,db,v)
 p0,p1,p2,p3=[ycol(i+k) for k in [-1,0,1,2]]
 cub=herm(p1,p2,(p2-p0)/2,(p3-p1)/2,u)
 for key,arr in [('linear',lin),('cubic',cub)]:
  z=d[key];err=float(np.mean(abs(truth-arr)));exc=float(np.maximum(np.maximum(-arr,arr-1),0).max());over=int(np.sum((arr< -1e-10)|(arr>1+1e-10)));local=int(np.sum((arr<lo-1e-10)|(arr>hi+1e-10)))
  assert math.isclose(z['mae'],err,abs_tol=1e-12) and math.isclose(z['exc'],exc,abs_tol=1e-12);assert z['over']==over and z['localOver']==local,(d['id'],n,key,local,z['localOver'])
  mx=max(mx,abs(z['mae']-err))
 diff=d['cubic']['mae']-d['linear']['mae'];counts[0 if diff<-1e-12 else 2 if diff>1e-12 else 1]+=1
print('P487 independently reversed separable Hermite endpoint/slope formula:',len(data),'x9216 centers, MAE max difference',mx,'cubic lower/equal/higher',counts)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (1440,320):
  c=b.new_context(viewport={'width':w,'height':940},offline=True,accept_downloads=True);q=c.new_page();err=[];remote=[];q.on('pageerror',lambda x:err.append(str(x)));q.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri())
  for f,n in [('high','17'),('spot','5'),('sharp','9'),('ramp','17')]:
   q.select_option('#field',f);q.select_option('#n',n);assert q.locator('#rows tr').count()==2 and q.locator('canvas').count()==4
  assert '0.000000' in q.locator('#rows tr').first.inner_text()
  with q.expect_download() as dl:q.click('#csv')
  assert Path(dl.value.path()).read_bytes()==(p/'evidence/metrics.csv').read_bytes()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not remote;c.close();print(w,'four actual field configurations, CSV, no overflow/errors/network PASS')
 b.close()
print('P487 PASS SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
