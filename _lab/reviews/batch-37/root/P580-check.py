from pathlib import Path
import sys,json,subprocess,numpy as np,os,hashlib,math,random
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p580-heated-cylinder-radial'
rng=random.Random(852);cases=[[.2+2.8*rng.random(),20*rng.random(),.2+9.8*rng.random(),.2+9.8*rng.random(),rng.random()] for _ in range(120)]+[[1,0,2,1,s] for s in [0,.5,1]]
vals=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>M.calc(...c))))"],cwd=p,input=json.dumps(cases),text=True));mx=0
for (R,Q,k,h,s),v in zip(cases,vals):
 # Integrate local heat generation over nested annuli via trapezoids, and integrate Fourier gradient inward.
 r=np.linspace(0,R,1001);density=2*math.pi*r*Q;gen=np.trapezoid(density,r);surf=gen/(2*math.pi*R*h)
 rr=np.linspace(R*s,R,501);at=surf+np.trapezoid(Q*rr/(2*k),rr);center=surf+np.trapezoid(Q*r/(2*k),r)
 for a,b in [(v['at'],at),(v['center'],center),(v['surface'],surf),(v['gen'],gen),(v['out'],gen),(v['flux'],Q*R*s/2)]:
  mx=max(mx,abs(a-b));assert abs(a-b)<1e-9
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#Q').fill('0');assert '等待' in t.locator('#status').inner_text();t.locator('#solve').click();assert all(float(x)==0 for x in t.locator('#metrics b').all_inner_texts());t.locator('#R').fill('0');t.locator('#solve').click();assert '超范围' in t.locator('#status').inner_text();assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print('123 fresh annulus numerical integral cases; max absolute residual',mx,'dual viewport actual Q=0/dirty/invalid PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
