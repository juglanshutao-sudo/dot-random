from pathlib import Path
import os,sys,json,hashlib,random,subprocess,numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p708-graybody-radiation-network'
rng=random.Random(708);cases=[dict(t1=rng.uniform(200,800),t2=rng.uniform(200,800),e1=rng.uniform(.1,1),e2=rng.uniform(.1,1)) for _ in range(180)]+[dict(t1=t1,t2=t2,e1=e1,e2=e2) for t1 in [200,800] for t2 in [200,800] for e1 in [.1,1] for e2 in [.1,1]]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(p=>M.solve(p))))"],cwd=p,input=json.dumps(cases),text=True))
mx=0
for a,r in zip(cases,out):
 t1,t2,e1,e2=(a[x] for x in ['t1','t2','e1','e2']);s=5.670374419e-8;u=np.linalg.solve([[1,-(1-e1)],[-(1-e2),1]],[e1*s*t1**4,e2*s*t2**4]);v=r['values'];q=u[0]-u[1];er=max(abs(v[0]-q),abs(v[1]-q));mx=max(mx,er);assert er<1e-9 and abs(r['rows'][0][1]-u[0])<1e-9 and abs(r['rows'][1][1]-u[1])<1e-9
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();e=[];t.on('pageerror',lambda x:e.append(str(x)));t.goto((p/'index.html').as_uri());t.locator('#t1').fill('300');t.locator('#t2').fill('300');assert not t.locator('#metrics b').count();t.locator('#solve').click();assert float(t.locator('#metrics b').first.inner_text())==0;t.locator('#t1').fill('199');t.locator('#solve').click();assert not t.locator('#metrics b').count() and not e and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'independent radiosity simultaneous linear equations max error',mx,'dual real UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
