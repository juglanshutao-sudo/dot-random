from pathlib import Path
import os,sys,json,hashlib,random,subprocess,gzip,math
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p727-log-dog-scale'
def oracle(shape,s,k):
 N=33;y,x=np.mgrid[-16:17,-16:17];im=np.ones((N,N))*.4 if shape=='flat' else (x>=0).astype(float) if shape=='edge' else np.exp(-(x*x+y*y)/(2*(2 if shape=='blob2' else 3.5)**2))
 def fftkernel(scale):
  r=int(np.ceil(4*scale));y,x=np.mgrid[-r:r+1,-r:r+1];g=np.exp(-(x*x+y*y)/(2*scale*scale));g/=np.sum(g);d=(x*x+y*y)/scale**4-2/scale**2;d2=g*d;d2-=g*np.sum(d2);gwrap=np.zeros((N,N));dwrap=np.zeros((N,N));np.add.at(gwrap,(y%N,x%N),g);np.add.at(dwrap,(y%N,x%N),d2);return np.fft.fft2(gwrap),np.fft.fft2(dwrap)
 a,la=fftkernel(s);b,_=fftkernel(s*k);f=np.fft.fft2(im);lo=np.fft.ifft2(f*la).real*s*s;dog=np.fft.ifft2(f*(b-a)).real/(k-1);return lo,dog
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());label=(p/'evidence/raw-sha256.txt').read_text().split()[0];assert hashlib.sha256(raw).hexdigest()==label;rows=json.loads(raw)
rng=random.Random(727);cases=[dict(shape=rng.choice(['blob2','blob35','edge','flat']),sigma=rng.uniform(1,4),k=rng.uniform(1.1,1.6)) for _ in range(32)]
more=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.experiment(x.shape,x.sigma,x.k))))"],input=json.dumps(cases),text=True,cwd=p));mx=0
for z in rows+more:
 lo,do=oracle(z['shape'],z['sigma'],z['k']);a=np.array(z['log']).reshape(33,33);b=np.array(z['dog']).reshape(33,33);err=max(np.max(np.abs(lo-a)),np.max(np.abs(do-b)));assert err<5e-13;mx=max(mx,err);assert abs(z['rmse']-np.sqrt(np.mean((lo-do)**2)))<5e-13
 if z['shape']=='flat':assert np.max(np.abs(a))<1e-13 and np.max(np.abs(b))<1e-13
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True,accept_downloads=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for shape,sigma,k in [('flat','4','1.6'),('blob2','2','1.1'),('edge','1','1.6')]:
   t.locator('#shape').select_option(shape);t.locator('#sigma').select_option(sigma);t.locator('#ratio').select_option(k)
   with t.expect_download() as down:t.locator('#download').click()
   z=json.loads(Path(down.value.path()).read_text());lo,do=oracle(shape,float(sigma),float(k));assert z['shape']==shape and abs(z['rmse']-np.sqrt(np.mean((lo-do)**2)))<5e-13;assert t.locator('#sweep tr').count()==6
   assert t.locator('canvas').count()==4 and t.locator('#metrics').inner_text()
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(rows),'archived +',len(more),'fresh full 2-D FFT torus oracle, max absolute',mx,'actual dual UI/export PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
