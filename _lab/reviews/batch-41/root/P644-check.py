from pathlib import Path
import os,sys,json,hashlib,math,subprocess,random,numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p644-eccentric-contact-impulse'
rng=random.Random(644);cases=[]
for i in range(240):
 vals=[rng.uniform(.5,5),rng.uniform(.5,5),rng.uniform(.2,5),rng.uniform(.2,5),rng.uniform(-2,2),rng.uniform(-2,2),rng.uniform(-3,3),rng.uniform(-3,3),rng.uniform(-2,2),rng.uniform(-2,2),rng.choice([0.,1.,rng.random()])]
 cases.append(vals)
cases += [[1,1,1,1,0,0,2,-1,0,0,e] for e in [0.,.5,1.]]+[[1,1,1,1,0,0,-2,1,2,-2,1.]]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');const a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>M.calc(...x))))"],cwd=p,input=json.dumps(cases),text=True))
for a,r in zip(cases,out):
 mA,mB,IA,IB,yA,yB,uA,uB,wA,wB,e=a
 v=np.array([uA,uB,wA,wB]);M=np.diag([mA,mB,IA,IB]);n=np.array([-1.,1.,yA,-yB]);g=n@v
 # Solve impulse-momentum and restitution constraint simultaneously, not scalar impulse formula.
 if g<0:
  A=np.block([[M,-n[:,None]],[n[None,:],np.zeros((1,1))]]);b=np.r_[M@v,-e*g];sol=np.linalg.solve(A,b);ref,J=sol[:4],sol[4]
 else:ref,J=v,0
 actual=np.array([r['after'][k] for k in ['u','v','w','z']]);assert np.allclose(ref,actual,rtol=1e-10,atol=1e-10) and abs(J-r['J'])<1e-9
 H=np.array([mA*yA,mB*yB,IA,IB]);P=np.array([mA,mB,0.,0.]);assert abs(H@ref-H@v)<1e-10 and abs(P@ref-P@v)<1e-10
 loss=.5*(v@M@v-ref@M@ref);assert abs(loss-r['loss'])<1e-9 and loss>=-1e-10
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errors=[];t.on('pageerror',lambda e:errors.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#e').fill('0');assert not t.locator('#rows tr').count();t.locator('#solve').click();assert t.locator('#rows tr').count()==7;t.locator('#e').fill('-1');t.locator('#solve').click();assert not t.locator('#rows tr').count();t.locator('#reset').click();assert t.locator('#rows tr').count()==7 and not errors and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh independent augmented impulse constraint solves, momentum/energy and real offline dual-width stale/invalid/reset PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
