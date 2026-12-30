import os,sys,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]);assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for A,s,H,R in [(0,1,3,.2),(1,.2,.7,1.2),(2,0,1,1),(2.1,.4,3,3),(12,.1,.2,.2),(8,1,1.3,2.5)]:
   for key,v in zip(['A','s','H','R'],[A,s,H,R]):pg.locator('#'+key).fill(str(v))
   assert pg.locator('#metrics b').count()==0 and not pg.locator('#chart').inner_html()
   pg.locator('#solve').click();c=1-A/2 if A<=2 else math.sqrt(2*A)-A;depth=lambda x:max(0,c+A*x*x)*H;root=0 if A<=2 else R*math.sqrt(-c/A);exp=[depth(0),depth(1),depth(s),root]
   for x,y in zip(pg.locator('#metrics b').all_inner_texts(),exp):assert math.isclose(float(x),y,rel_tol=5.2e-5,abs_tol=1e-10),(x,y)
   assert pg.locator('#chart polygon').count()==1
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#A').fill('13');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#near').click();assert '轴心刚触底' in pg.locator('#chart').text_content()
  pg.locator('#dry').click();assert '中央露底' in pg.locator('#chart').text_content()
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p594-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: six depth/threshold cases all metrics, dry/near/reset/stale/invalid, SVG/overflow/offline')
 b.close()
