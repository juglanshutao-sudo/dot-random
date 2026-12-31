from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
import numpy as np
from scipy.optimize import brentq
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p772-wedge-static-friction'
rng=random.Random(772);cases=[dict(alpha=rng.uniform(0,40),mu=rng.uniform(0,.8),force=rng.uniform(-3,6)) for _ in range(170)]+[dict(alpha=0,mu=0,force=0),dict(alpha=30,mu=1/math.sqrt(3),force=0)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mx=0
for a,r in zip(cases,out):
 angle=math.radians(a['alpha']);mu=a['mu'];F=a['force'];s,c=math.sin(angle),math.cos(angle);A=np.array([[c,s],[s,-c]])
 def contact(F):return np.linalg.solve(A,np.array([1,F]))
 N,f=contact(F);low=brentq(lambda x: contact(x)[1]-mu*contact(x)[0],-20,20);high=brentq(lambda x: contact(x)[1]+mu*contact(x)[0],-20,20)
 for q,v in zip([low,high],r['values'][:2]):assert abs(q-v)<1e-11;mx=max(mx,abs(q-v))
 assert abs(r['rows'][2][1]-N)<1e-12 and abs(r['rows'][3][1]-f)<1e-12
 want=N>=0 and abs(f)<=mu*N+1e-11;assert bool(r['rows'][0][1])==want
 assert bool(r['rows'][1][1])==(low<=1e-12)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for k,v in [('alpha','0'),('mu','0.4'),('force','0')]:t.locator('#'+k).fill(v)
  assert not t.locator('#metrics b').count();t.locator('#solve').click();r=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert r==[-.4,.4,0,.4]
  t.locator('#mu').fill('1');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh independent force balance matrix and friction boundary roots; max abs',mx,'real dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
