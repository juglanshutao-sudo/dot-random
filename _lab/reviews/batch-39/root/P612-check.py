from pathlib import Path
import sys,json,subprocess,os,hashlib,random,numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p612-series-magnetic-reluctance'
rng=random.Random(612);cases=[[rng.uniform(.2,5),rng.uniform(1,1000),rng.uniform(0,.5),rng.uniform(.2,5),rng.uniform(-2,2)] for _ in range(200)]+[[1,100,g,A,F] for g in [0,.05,.5] for A in [.2,5] for F in [-2,0,2]]
out=json.loads(subprocess.check_output(['node','-e',"const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>m.calc(...x))))"],cwd=p,input=json.dumps(cases),text=True));mx=0
for (l,mu,g,A,F),v in zip(cases,out):
 # Unknowns B,Hc,Hg,Phi, independent field continuity and ideal Ampere-loop equation.
 mat=np.array([[1,-mu,0,0],[1,0,-1,0],[-A,0,0,1],[0,l,g,0]])
 q=np.linalg.solve(mat,[0,0,0,F]);ref=[v['B'],v['Hc'],v['Hg'],v['phi']];mx=max(mx,np.max(np.abs(q-ref)));assert np.max(np.abs(q-ref))<1e-9
 assert abs(v['dc']+v['dg']-F)<1e-10 and abs(v['share']+v['ratio']-1)<1e-12
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#g').fill('0');t.locator('#F').fill('0');assert '等待' in t.locator('#status').inner_text();t.locator('#solve').click();assert '无气隙' in t.locator('#rows').inner_text() and float(t.locator('#metrics b').nth(1).inner_text())==0;t.locator('#mu').fill('0');t.locator('#solve').click();assert '超范围' in t.locator('#status').inner_text();assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh independent linear boundary equations max abs',mx,'dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
