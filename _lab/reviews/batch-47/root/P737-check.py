from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
import numpy as np
from scipy.special import fresnel
from scipy.integrate import simpson
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p737-straight-edge-fresnel'
rng=random.Random(737);cases=[dict(u=rng.choice([0,-6,6,rng.uniform(-6,6)]),n=rng.choice([16,32,128,512,1024])) for _ in range(150)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p))
mx=0;refmax=0;coarsemax=0
def intensity(C,S):return ((.5+C)**2+(.5+S)**2)/2
for a,r in zip(cases,out):
 u,n=a['u'],a['n'];x=np.linspace(0,u,n+1);z=np.exp(.5j*np.pi*x*x);v=simpson(z,x=x);xm=(x[:-1]+x[1:])/2;m=np.mean(np.exp(.5j*np.pi*xm*xm))*u
 si=intensity(v.real,v.imag);mi=intensity(m.real,m.imag);assert abs(r['values'][0]-si)<1e-12 and abs(r['values'][1]-mi)<1e-12
 assert abs(r['rows'][0][1]-v.real)<1e-12 and abs(r['rows'][1][1]-v.imag)<1e-12;mx=max(mx,abs(r['values'][0]-si),abs(r['values'][1]-mi))
 S,C=fresnel(u);exact=intensity(C,S);e=abs(r['values'][0]-exact)
 if n==1024:refmax=max(refmax,e);assert e<1e-6
 if n==16:coarsemax=max(coarsemax,e)
 assert r['values'][2]==(0 if u<0 else 1 if u>0 else None)
assert coarsemax>.01
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errors=[];remote=[];t.on('pageerror',lambda e:errors.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#u').fill('0');t.locator('#n').fill('1024');assert not t.locator('#metrics b').count();t.locator('#solve').click();v=t.locator('#metrics b').all_inner_texts();assert float(v[0])==float(v[1])==.25 and v[2]=='不定义' and float(v[3])==0
  t.locator('#u').fill('-6');t.locator('#solve').click();S,C=fresnel(-6);assert abs(float(t.locator('#metrics b').first.inner_text())-intensity(C,S))<1e-6
  t.locator('#n').fill('17');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not errors and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print('150 fresh SciPy complex composite quadrature vs independent special-function truth; scheme max',mx,'n1024 truth max',refmax,'n16 counterexample max',coarsemax,'dual offline UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
