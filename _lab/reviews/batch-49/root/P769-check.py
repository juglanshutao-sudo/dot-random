from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p769-gaussian-packet-dispersion'
rng=random.Random(769);cases=[dict(s=rng.uniform(.5,2),t=rng.choice([0,6,rng.uniform(0,6)]),L=rng.uniform(5,16),n=rng.choice([64,128,256,512])) for _ in range(100)]+[dict(s=.5,t=6,L=5,n=128),dict(s=1,t=2,L=16,n=512)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mx=0;errmax=0
for a,r in zip(cases,out):
 s,t,L,n=[a[k] for k in ['s','t','L','n']];dx=2*L/n;x=np.linspace(-L,L,n,endpoint=False);k=2*np.pi*np.fft.fftfreq(n,d=dx);psi=np.exp(-x*x/(4*s*s));psi/=np.linalg.norm(psi)*math.sqrt(dx);z=np.fft.ifft(np.fft.fft(psi)*np.exp(-.5j*k*k*t));rho=abs(z)**2
 st=math.sqrt(s*s+t*t/(4*s*s));ana=np.exp(-x*x/(2*st*st))/(math.sqrt(2*np.pi)*st);mass=float(rho.sum()*dx);rms=math.sqrt(float((rho*x*x).sum()*dx/mass));e=float(abs(rho-ana).sum()*dx);ref=[st,rms,mass,e]
 for q,v in zip(ref,r['values']):assert abs(q-v)<1e-11;mx=max(mx,abs(q-v))
 assert np.max(abs(rho-r['density']))<1e-11 and abs(mass-1)<1e-12;errmax=max(errmax,e)
assert errmax>.05
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errors=[];remote=[];t.on('pageerror',lambda e:errors.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for k,v in [('s','1'),('t','0'),('L','16'),('n','512')]:t.locator('#'+k).fill(v)
  assert not t.locator('#metrics b').count();t.locator('#solve').click();v=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert abs(v[0]-1)<1e-8 and abs(v[1]-1)<1e-7 and abs(v[2]-1)<1e-8
  t.locator('#t').fill('2');t.locator('#solve').click();v=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert abs(v[0]-math.sqrt(2))<1e-5 and abs(v[1]-v[0])<1e-5
  t.locator('#n').fill('100');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not errors and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh NumPy spectral periodic solutions and independent Gaussian moments; max numerical difference',mx,'max finite-domain L1 counterexample',errmax,'real dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
