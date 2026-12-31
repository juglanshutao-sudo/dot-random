from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p836-banked-curve-static-band'
rng=random.Random(836);cases=[dict(theta=rng.uniform(0,50),mu=rng.random(),v=rng.uniform(0,4)) for _ in range(160)]+[dict(theta=t,mu=m,v=v) for t in [0,30,45,50] for m in [0,.5,1] for v in [0,1,4]]
res=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mx=0
for x,r in zip(cases,res):
 a=math.radians(x['theta']);s,c=math.sin(a),math.cos(a);m=x['mu'];y=x['v']**2
 N,F=np.linalg.solve([[s,-c],[c,s]],[y,1]);lo=r['values'][0];hi=r['values'][1];inside=abs(F)<=m*N+1e-12
 assert abs(F/N-r['values'][2])<1e-12 and abs(N-r['values'][3])<1e-12 and bool(r['rows'][0][1])==inside
 # Boundary independently solve using the general statics system.
 def stat(v):return np.linalg.solve([[s,-c],[c,s]],[v*v,1])
 if lo>0:
  NN,FF=stat(lo);assert abs(FF-m*NN)<1e-12
 else:assert s<=m*c+1e-12
 if hi is not None:
  NN,FF=stat(hi);assert abs(FF+m*NN)<=max(1e-10,abs(NN)*1e-12)
 else:assert c<=m*s+1e-12
 mx=max(mx,abs(np.linalg.norm([r['rows'][3][1],r['rows'][4][1]])))
with sync_playwright() as w:
 B=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  C=B.new_context(viewport={'width':width,'height':850},offline=True);t=C.new_page();e=[];net=[];t.on('pageerror',lambda q:e.append(str(q)));t.on('request',lambda q:net.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for k,v in [('theta','0'),('mu','0.5'),('v','0.5')]:t.locator('#'+k).fill(v)
  t.locator('#solve').click();m=[float(v) for v in t.locator('#metrics b').all_inner_texts()];assert abs(m[1]-math.sqrt(.5))<1e-5 and abs(m[2]+.25)<1e-7
  t.locator('#v').fill('1');t.locator('#solve').click();m=[float(v) for v in t.locator('#metrics b').all_inner_texts()];assert m[2]==-1
  t.locator('#theta').fill('45');t.locator('#mu').fill('1');t.locator('#solve').click();assert '无有限上限' in t.locator('#metrics').inner_text()
  t.locator('#theta').fill('51');t.locator('#solve').click();assert not t.locator('#metrics b').count()
  t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not e and not net and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');C.close()
 B.close()
print(len(cases),'fresh independent radial/vertical equilibrium matrix and friction boundaries, max residual',mx,'dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
