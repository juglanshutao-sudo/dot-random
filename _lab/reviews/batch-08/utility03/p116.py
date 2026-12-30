from pathlib import Path
import os,math,hashlib
from playwright.sync_api import sync_playwright
root=(Path(__file__).resolve().parents[4]/'p116-gas-path')
print('SHA',hashlib.sha256((root/'index.html').read_bytes()).hexdigest())
def near(a,b,rel=1e-7,eps=1e-6):assert math.isclose(a,b,rel_tol=rel,abs_tol=eps),(a,b)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 cases=[('isoT',1,300,10,20,450,1.4),('isoT',10,1000,.5,.1,50,1.667),('isoP',.1,150,100,20,50,1.1),('isoP',10,1000,.5,2.5,50,1.667),('isoV',.1,150,100,20,50,1.1),('isoV',10,1000,.5,.1,3000,1.667),('adia',10,1000,.5,.1,50,1.667),('adia',.1,150,100,500,50,1.1),('isoT',1,300,10,10,300,1.4)]
 R=8.314462618
 for mode,n,T1,V1,V2,T2,gamma in cases:
  params=dict(mode=mode,n=n,T1=T1,V1=V1,V2=V2,T2=T2,gamma=gamma)
  pg.locator('#mode').select_option(mode)
  for k in ['n','T1','V1','V2','T2','gamma']:
   if pg.locator('#'+k).is_enabled():pg.locator('#'+k).fill(str(params[k]))
  pg.locator('#solve').click()
  r=pg.evaluate('(p)=>M.solve(p)',params)
  # Reconstruct thermodynamic path in SI m^3 and Pa, integrate independent midpoint rule.
  cv=R/(gamma-1);v1=V1/1000;v2=(V1 if mode=='isoV' else V2)/1000
  def temp(v,u):
   if mode=='isoV':return T1+(T2-T1)*u
   if mode=='isoT':return T1
   if mode=='isoP':return T1*v/v1
   return T1*math.exp((gamma-1)*(math.log(v1)-math.log(v)))
  N=100000
  W=sum(n*R*temp(v1+(v2-v1)*(i+.5)/N,(i+.5)/N)/(v1+(v2-v1)*(i+.5)/N)*(v2-v1)/N for i in range(N))
  U=n*cv*(temp(v2,1)-T1);Q=W+U
  near(r['start']['P']*1000,n*R*T1/v1);near(r['end']['P']*1000,n*R*temp(v2,1)/v2)
  near(r['W'],W);near(r['U'],U);near(r['Q'],Q,eps=max(1e-6,abs(W)*1e-7))
  assert abs(r['residual'])<1e-7
  if mode=='adia':near(r['Q'],0)
  for idx,expected in enumerate([r['W'],r['Q'],r['U']]):
   near(float(pg.locator('#stats b').nth(idx).inner_text()),expected,rel=5e-6,eps=1e-7)
  print('PASS SI midpoint/energy',params)
 pg.locator('#n').fill('');assert pg.locator('#pos').is_disabled();pg.locator('#solve').click();assert '无效' in pg.locator('#status').inner_text()
 pg.locator('#n').fill('1');pg.locator('#V1').fill('10');pg.locator('#V2').fill('51');pg.locator('#solve').click();assert '超出' in pg.locator('#status').inner_text()
 pg.locator('#expand').click();pg.locator('#pos').fill('200');assert pg.locator('#point b').count()==3
 for width in [320,1440]:
  pg.set_viewport_size({'width':width,'height':950});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not errs,errs;assert all(u.startswith(('file:','blob:','data:')) for u in req)
 print('PASS 9 SI numerical-work oracle cases + invalid/stale/slider + 320/1440 offline');b.close()
