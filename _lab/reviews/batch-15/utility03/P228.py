from pathlib import Path
import os,math,json,subprocess,hashlib
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p228-laminar-pipe')
sha='9068a8e4737ff31201bb6a455456c957cf56b3d0845b4d649a8af8a05254d83c'
assert hashlib.sha256((p/'index.html').read_bytes()).hexdigest()==sha
assert json.loads((p/'project.json').read_text())['version']=='0.1.0'
def oracle(c):
 mode,D,L,mu,rho,s=c;r=D/2000;visc=mu/1000;A=math.pi*r*r
 # Independent integral of u(r)=(-dp/dx)(r_wall^2-r^2)/(4μ)
 # Q=integral(2πr u(r)dr)=πr_wall^4(dp/L)/(8μ)
 conductance=math.pi*r**4/(8*visc*L)
 Q=s*conductance if mode=='pressure' else s/(60*1000)
 dp=Q/conductance;u=Q/A;u_max=(dp/L)*r*r/(4*visc);Re=rho*abs(u)*2*r/visc
 f=None if Re==0 else abs(dp)*2*r/(L*rho*u*u/2)
 entry=0.05*Re*2*r
 return dict(A=A,R=1/conductance,Q=Q,dp=dp,u=u,uMax=u_max,re=Re,entry=entry,darcy=f,laminarCandidate=Re<2300,entryCandidate=L>=entry)
cases=[(mode,D,L,mu,rho,value) for mode in ['pressure','flow'] for D,L,mu,rho in [(.1,.01,.01,1),(500,1000,1e5,30000),(5,1,1,1000),(20,.02,4,800),(80,10,.1,1000)] for value in [-1e7,-1,0,1,1e7]]
js="const M=require("+json.dumps(str(p/'model.js'))+");let cases=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(cases.map(c=>M.solve(...c))));"
res=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for c,r in zip(cases,res):
 o=oracle(c)
 for k,v in o.items():
  if isinstance(v,bool) or v is None:assert r[k]==v,(c,k,r[k],v)
  else:assert math.isclose(r[k],v,rel_tol=1e-10,abs_tol=1e-12),(c,k,r[k],v)
print('PASS',len(cases),'independent velocity profile integral, Darcy definition and applicability screen')
with sync_playwright() as play:
 b=play.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  q=b.new_page(viewport={'width':width,'height':900},offline=True);errs=[];req=[]
  q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
  for c in [('pressure',5,1,1,1000,-100),('flow',5,1,1,1000,0),('flow',5,1,1,1000,10000),('pressure',.1,.01,.01,1,1e7),('flow',500,1000,1e5,30000,-1e7)]:
   mode,*params=c;o=oracle(c);q.locator('#mode').select_option(mode)
   for k,v in zip(['D','L','mu','rho','input'],params):q.locator('#'+k).fill(str(v))
   q.locator('#solve').click()
   vals=[float(x.inner_text()) for x in q.locator('#stats b').all()]
   for actual,expected in zip(vals,[o['Q']*60000,o['dp'],o['re']]):assert math.isclose(actual,expected,rel_tol=2e-6,abs_tol=1e-9)
   for tr,k in zip(q.locator('#result tr').all(),['u','uMax','R','darcy','entry']):
    actual=tr.locator('td').nth(1).inner_text();assert actual=='—' if o[k] is None else math.isclose(float(actual),o[k],rel_tol=2e-6,abs_tol=1e-9)
   assert ('警告' in q.locator('#status').inner_text())==(not(o['laminarCandidate'] and o['entryCandidate']))
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.locator('#D').fill('0');assert not q.locator('#result tr').count();q.locator('#solve').click();assert not q.locator('#stats b').count()
  q.locator('#reset').click()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs and all(x.startswith(('file:','blob:','data:')) for x in req)
  q.screenshot(path=str(Path(__file__).parent/f'P228-{width}.png'),full_page=True);q.close();print(width,'PASS five cases, both directions/zero/extremes, invalid/stale, offline')
 b.close()
