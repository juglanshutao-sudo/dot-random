from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p785-periodic-2d-heat-gaussian'
rng=random.Random(785);cases=[dict(sx=rng.uniform(.5,2),sy=rng.uniform(.5,2),a=rng.uniform(.1,2),t=rng.choice([0,5,rng.uniform(0,5)]),L=rng.uniform(4,12),n=rng.choice([32,64,128])) for _ in range(48)]+[dict(sx=2,sy=2,a=2,t=5,L=4,n=64)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mx=0;errmax=0
for a,r in zip(cases,out):
 sx,sy,alpha,t,L,n=[a[k] for k in ['sx','sy','a','t','L','n']];dx=2*L/n;x=np.linspace(-L,L,n,endpoint=False);k=2*np.pi*np.fft.fftfreq(n,d=dx);initial=np.exp(-.5*((x[None,:]/sx)**2+(x[:,None]/sy)**2));initial/=initial.sum()*dx*dx
 out2=np.fft.ifft2(np.fft.fft2(initial)*np.exp(-alpha*t*(k[:,None]**2+k[None,:]**2))).real;wx=math.sqrt(sx*sx+2*alpha*t);wy=math.sqrt(sy*sy+2*alpha*t);analytic=np.exp(-.5*((x[None,:]/wx)**2+(x[:,None]/wy)**2))/(2*math.pi*wx*wy);err=float(abs(out2-analytic).sum()*dx*dx);mass=float(out2.sum()*dx*dx)
 for x,y in zip([wx,wy,mass,err],r['values']):assert abs(x-y)<1e-11;mx=max(mx,abs(x-y))
 assert np.max(abs(out2-r['field']))<1e-11 and np.max(abs(analytic-r['analytic']))<1e-11 and abs(mass-1)<1e-12;errmax=max(errmax,err)
assert errmax>.3
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for k,v in [('sx','1'),('sy','2'),('a','1'),('t','0'),('L','12'),('n','64')]:t.locator('#'+k).fill(v)
  assert not t.locator('#metrics b').count();t.locator('#solve').click();v=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert v[:3]==[1,2,1]
  t.locator('#t').fill('2');t.locator('#solve').click();v=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert abs(v[0]-math.sqrt(5))<1e-5 and abs(v[1]-math.sqrt(8))<1e-5 and abs(v[2]-1)<1e-7
  t.locator('#n').fill('48');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh full 2D FFT heat fields and independent infinite Gaussian moments; max differences',mx,'finite torus L1 counterexample',errmax,'actual offline dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
