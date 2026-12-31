from pathlib import Path
import sys,os,json,math,random,subprocess,hashlib
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p788-resistor-johnson-network'
rng=random.Random(788);cases=[dict(r1=10*1000**rng.random(),r2=10*1000**rng.random(),t1=rng.uniform(200,400),t2=rng.uniform(200,400),bw=10**rng.uniform(0,5)) for _ in range(180)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(x))))"],input=json.dumps(cases),text=True,cwd=p));mx=0
k=1.380649e-23
for a,r in zip(cases,out):
 r1,r2,t1,t2,bw=[a[k] for k in ['r1','r2','t1','t2','bw']];sd=np.diag([4*k*t1*r1,4*k*t2*r2]);s_series=float(np.array([1,1])@sd@np.array([1,1]));i1=np.linalg.solve(np.array([[1/r1+1/r2]]),np.array([[1/r1,1/r2]]))[0];s_parallel=float(i1@sd@i1)
 ref=[math.sqrt(s_series)*1e9,math.sqrt(s_parallel)*1e9,math.sqrt(s_series*bw)*1e9,math.sqrt(s_parallel*bw)*1e9]
 for x,y in zip(ref,r['values']):assert abs(x-y)<1e-9;mx=max(mx,abs(x-y))
 rp=(1/r1+1/r2)**-1;assert abs(r['rows'][0][1]-s_series/(4*k*(r1+r2)))<1e-9 and abs(r['rows'][1][1]-s_parallel/(4*k*rp))<1e-9
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  for key,val in [('r1','1000'),('r2','1000'),('t1','300'),('t2','300'),('bw','100')]:t.locator('#'+key).fill(val)
  assert not t.locator('#metrics b').count();t.locator('#solve').click();v=[float(x) for x in t.locator('#metrics b').all_inner_texts()];assert abs(v[0]/v[1]-2)<1e-5 and abs(v[2]/v[0]-10)<1e-5
  t.locator('#bw').fill('0');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()==4
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh independent covariance propagation and nodal equations; max abs',mx,'real dual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
