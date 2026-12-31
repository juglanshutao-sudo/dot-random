import os,sys,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]);assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for T,I,J,om,theta in [(1,1,1.5,10,45),(.1,.2,.2,-20,5),(5,5,5,-.5,85),(2.1,2,1,7,25),(.4,1.5,3,20,70),(2,1,5,1,60)]:
   for key,v in zip(['T','I','J','w','theta'],[T,I,J,om,theta]):pg.locator('#'+key).fill(str(v))
   assert pg.locator('#metrics b').count()==0 and not pg.locator('#chart').inner_html()
   pg.locator('#solve').click();L=I*om; torque=T*math.sin(math.radians(theta));Omega=torque/(L*math.sin(math.radians(theta)));rho=abs(Omega/om);eta=abs(J*Omega/L);exp=[Omega,L,torque,rho]
   for x,y in zip(pg.locator('#metrics b').all_inner_texts(),exp):assert math.isclose(float(x),y,rel_tol=5.2e-5,abs_tol=1e-10),(x,y)
   assert ('两个小量指标通过' if rho<=.05 and eta<=.05 else '慢进动公式不可靠') in pg.locator('#note').inner_text()
   assert ('进动 +z' if Omega>0 else '进动 −z') in pg.locator('#chart').text_content()
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#I').fill('5');pg.locator('#J').fill('.2');pg.locator('#solve').click();assert '不满足' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p610-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: six vector torque/precession cases all metrics incl sign/validity gate stale/invalid/reset; SVG/overflow/offline')
 b.close()
