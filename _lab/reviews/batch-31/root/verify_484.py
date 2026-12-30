from pathlib import Path
import os,sys,json,hashlib,subprocess,math
import numpy as np
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4];p=next(r.glob('p484-*'))
cases=[(a,e,mu,f) for a in [.2,1,5] for e in [0,.1,.5,.9] for mu in [.1,2,10] for f in [0,.001,.125,.5,.8,.999,1]]
data=json.loads(subprocess.check_output(['node','-e','const M=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(a=>M.solve(...a))))',json.dumps(cases)],cwd=p,text=True))
u,w=np.polynomial.legendre.leggauss(64);mx=0
for (a,e,mu,f),z in zip(cases,data):
 M=math.tau*f;E=M
 if e>.7 and f not in (0,1):E=math.pi
 for _ in range(200):
  step=(E-e*math.sin(E)-M)/(1-e*math.cos(E));E-=step
  if abs(step)<1e-13:break
 assert abs(E-e*math.sin(E)-M)<1e-10
 b=math.sqrt(a*a-(a*e)**2);rs=a*(1-e*math.cos(E));x=a*(math.cos(E)-e);y=b*math.sin(E);angle=0 if f==0 else math.tau if f==1 else math.atan2(y,x)%math.tau
 # Area via the integral of 1/2 det(r, dr/dE).
 ts=E*(u+1)/2;area=E/4*float(np.dot(w,a*b*(1-e*np.cos(ts))))
 for key,val in [('E',E),('v',angle),('b',b),('r',rs),('x',x),('y',y),('area',area),('T',math.tau/math.sqrt(mu/a**3)),('areafrac',area/(math.pi*a*b))]:
  mx=max(mx,abs(z[key]-val));assert math.isclose(z[key],val,abs_tol=1e-10,rel_tol=1e-10),(key,z[key],val)
 print('',end='')
print('P484',len(cases),'independent Newton anomalies and determinant area quadrature, max computed absolute delta',mx)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (1440,320):
  c=b.new_context(viewport={'width':w,'height':900},offline=True);q=c.new_page();err=[];remote=[];q.on('pageerror',lambda x:err.append(str(x)));q.on('request',lambda x:remote.append(x.url) if x.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri())
  for f in ['.125','.5','1']:
   q.locator('#e').fill('.9');q.locator('#f').fill(f);assert q.locator('#rows tr').count()==0;q.locator('#solve').click();assert q.locator('#rows tr').count()==7
   assert abs(float(q.locator('#metrics b').nth(2).inner_text().rstrip('%'))-100*float(f))<1e-5
   assert q.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.x+b.width<=v.x+v.width&&b.y>=v.y&&b.y+b.height<=v.y+v.height})')
  q.locator('#e').fill('1');q.locator('#solve').click();assert q.locator('#rows tr').count()==0;q.locator('#reset').click();assert q.locator('#rows tr').count()==7
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not remote;c.close();print(w,'actual high eccentricity fractions/endpoints, shape text bounds, stale, invalid, offline PASS')
 b.close()
print('P484 PASS SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
