from pathlib import Path
import os,sys,json,hashlib,math,random,subprocess,numpy as np
from numpy.polynomial.legendre import leggauss
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p660-curved-gate-resultant'
rng=random.Random(660);cases=[[rng.uniform(.2,3),rng.uniform(0,3),rng.uniform(.2,3),rng.uniform(.5,5)] for _ in range(160)]+[[R,d,b,g] for R in [.2,3] for d in [0,3] for b in [.2,3] for g in [.5,5]]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(a=>M.calc(...a))))"],cwd=p,input=json.dumps(cases),text=True))
x,w=leggauss(64);t=(x+1)*math.pi/4;w*=math.pi/4
maxerr=0
for (R,d,b,g),r in zip(cases,out):
 # Gaussian quadrature of positive normal pressure directly (not Simpson or closed form).
 force=(w*g*b*R*(d+R*np.sin(t)))@np.column_stack([np.cos(t),np.sin(t)])
 assert np.allclose(force,[r['fx'],r['fz']],rtol=1e-12,atol=1e-12)
 e=float(np.max(np.abs(force-[r['nx'],r['nz']])));maxerr=max(maxerr,e);assert e<2e-8
 assert abs(r['F']-np.linalg.norm(force))<1e-10 and abs(r['angle']-math.degrees(math.atan2(force[1],force[0])))<1e-10
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#R').fill('2');t.locator('#d').fill('0');assert not t.locator('#rows tr').count();t.locator('#solve').click();assert t.locator('#metrics b').count()==4;t.locator('#R').fill('3.1');t.locator('#solve').click();assert not t.locator('#rows tr').count();t.locator('#reset').click();assert t.locator('#rows tr').count()==2 and not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh 64-point Gaussian pressure-vector integrals, Simpson max discrepancy',maxerr,'positive magnitudes and direction, actual offline dual width PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
