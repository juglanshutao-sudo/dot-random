from pathlib import Path
import sys,os,hashlib,json,math,random,subprocess
from scipy.integrate import quad
from scipy.optimize import brentq
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p724-ideal-gas-process-contrast'
rng=random.Random(724);cases=[dict(t=rng.uniform(200,800),pr=rng.choice([1,.1,rng.uniform(.1,1)]),gamma=rng.uniform(1.1,1.67),r=rng.uniform(100,500)) for _ in range(140)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mx=0
for a,z in zip(cases,out):
 t,p2,g,r=a['t'],a['pr'],a['gamma'],a['r'];cp=r+r/(g-1);ds=quad(lambda p:-r/p,1,p2)[0];ts=brentq(lambda T:quad(lambda x:cp/x,t,T)[0]+ds, t*.1,t,xtol=1e-10) if p2<1 else t
 ref=[t,ts,quad(lambda T:cp,ts,t)[0]/1000,ds]
 for x,y in zip(ref,z['values']):assert abs(x-y)<1e-7;mx=max(mx,abs(x-y))
 assert abs(z['rows'][2][1])<1e-8
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];remote=[];t.on('pageerror',lambda e:errs.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None)
  t.goto((p/'index.html').as_uri());t.locator('#pr').fill('1');assert not t.locator('#metrics b').count();t.locator('#solve').click();v=[float(s) for s in t.locator('#metrics b').all_inner_texts()];assert v[0]==v[1] and v[2:]==[0,0]
  t.locator('#pr').fill('.1');t.locator('#solve').click();v=[float(s) for s in t.locator('#metrics b').all_inner_texts()];assert v[0]>v[1] and v[2]>0 and v[3]>0
  t.locator('#gamma').fill('1');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not errs and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print('140 fresh entropy integral and root solve comparisons; max absolute residual',mx,'real offline dual viewport PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
