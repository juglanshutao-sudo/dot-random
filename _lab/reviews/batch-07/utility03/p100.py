from pathlib import Path
import os,math,hashlib
from playwright.sync_api import sync_playwright
root=(Path(__file__).resolve().parents[4]/'p100-gate-pressure')
print('SHA',hashlib.sha256((root/'index.html').read_bytes()).hexdigest())
def near(x,y,rel=2e-7,eps=1e-7):assert math.isclose(x,y,rel_tol=rel,abs_tol=eps),(x,y)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 for L,wide,h,deg,rho,g in [(3,2,0,90,1000,9.81),(3,2,-1,90,1000,9.81),(4,1,3,33,1100,9),(4,1,-.77,33,1000,9.81),(5,2,2,0,1000,9.81),(3,2,-4,90,1000,9.81),(3,2,0,0,1000,9.81),(.1,.1,100,90,2000,20),(50,50,-20,90,2000,20),(50,50,100,0,2000,20)]:
  p0=dict(L=L,b=wide,h=h,angle=deg,rho=rho,g=g)
  for k,v in p0.items():pg.locator('#'+k).fill(str(v))
  pg.locator('#solve').click()
  r=pg.evaluate('(p)=>M.solve(p)',p0)
  sine=math.sin(math.radians(deg));N=120000;step=L/N
  # Composite midpoint integral on entire panel: no use of author wet-length or CP formula.
  F=0.;moment=0.
  for i in range(N):
   s=(i+.5)*step
   d=max(0,h+s*sine)
   f=rho*g*wide*d*step
   F+=f;moment+=s*f
  near(r['F'],F);near(r['topMoment'],moment)
  if F:
   near(r['cp'],moment/F);near(r['cpDepth'],h+moment/F*sine)
   near(float(pg.locator('#stats b').first.inner_text()),F/1000,rel=6e-6)
  else:
   assert r['cp'] is None and '未定义' in pg.locator('#stats b').nth(1).inner_text()
  print('PASS independent midpoint pressure',p0)
 pg.locator('#L').fill('');assert pg.locator('#stats b').count()==0;pg.locator('#solve').click();assert '无效' in pg.locator('#status').inner_text()
 pg.locator('#L').fill('5');pg.locator('#angle').fill('91');pg.locator('#solve').click();assert '无效' in pg.locator('#status').inner_text()
 pg.locator('#angle').fill('45');pg.locator('#solve').click()
 assert pg.locator('#pressure path').first.get_attribute('fill')=='none'
 for width in [320,1440]:
  pg.set_viewport_size({'width':width,'height':950});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth'),(width,pg.evaluate('document.documentElement.scrollWidth'))
 assert not errs,errs;assert all(u.startswith(('file:','blob:','data:')) for u in req),req
 print('PASS 10 midpoint cases, UI invalid/blank, 320/1440 offline');b.close()
