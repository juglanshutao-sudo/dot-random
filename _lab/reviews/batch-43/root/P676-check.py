from pathlib import Path
import os,sys,json,hashlib,random,subprocess,math,cmath
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p676-two-source-path-pattern'
rng=random.Random(676);cases=[[rng.uniform(.2,3),rng.uniform(1,15),rng.uniform(-180,180),rng.uniform(-90,90)] for _ in range(240)]+[[d,r,p,t] for d in [.2,3] for r in [1,15] for p in [-180,0,180] for t in [-90,0,90]]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(a=>M.calc(...a))))"],cwd=p,input=json.dumps(cases),text=True))
mx=0
for (d,r,phase,t),z in zip(cases,out):
 R=d*r;theta=math.radians(t);x=R*math.sin(theta);y=R*math.cos(theta);r1=math.hypot(x+d/2,y);r2=math.hypot(x-d/2,y)
 # Independently compute received complex phasor amplitude from actual point positions and path lengths.
 e1=R/(2*r1)*cmath.exp(-2j*math.pi*r1);e2=R/(2*r2)*cmath.exp(1j*math.radians(phase)-2j*math.pi*r2)
 exact=abs(e1+e2)**2;plane=abs((1+cmath.exp(1j*(math.radians(phase)+2*math.pi*d*math.sin(theta))))/2)**2
 for key,val in [('r1',r1),('r2',r2),('exact',exact),('plane',plane),('err',abs(exact-plane)),('delta',r2-r1)]:
  err=abs(z[key]-val);mx=max(mx,err);assert err<2e-11,(key,err)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#d').fill('1');assert not t.locator('#metrics b').count();t.locator('#solve').click();assert t.locator('#metrics b').count()>0;t.locator('#d').fill('4');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()>0 and not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh independent coordinate/complex phasor superposition cases, max discrepancy',mx,'actual offline dual width PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
