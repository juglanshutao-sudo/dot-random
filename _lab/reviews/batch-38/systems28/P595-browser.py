import os,sys,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]);assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for q,I,B,n,W,t in [(-1,1,1,1,1,.5),(1,3,-3,.2,.2,.2),(-1,-2,3,2.4,3,1.2),(1,0,2,1,1,1),(-1,1,0,4,2,3),(1,-1,-3,.8,2.2,.5)]:
   pg.locator('#q').select_option(str(q))
   for key,v in zip(['I','B','n','w','t'],[I,B,n,W,t]):pg.locator('#'+key).fill(str(v))
   assert pg.locator('#metrics b').count()==0 and not pg.locator('#chart').inner_html()
   pg.locator('#solve').click();vx=I/(q*n*W*t);mag=-q*vx*B;ey=-mag/q;V=-ey*W
   for x,y in zip(pg.locator('#metrics b').all_inner_texts(),[vx,ey,V,mag]):assert math.isclose(float(x),y,rel_tol=5.2e-5,abs_tol=1e-10),(x,y)
   assert ('无霍尔电压' if V==0 else '+y侧电势较高' if V>0 else '−y侧电势较高') in pg.locator('#note').inner_text()
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#t').fill('0');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p595-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: six signed Hall cases all metrics and polarity, zero/invalid/stale/reset, SVG/overflow/offline')
 b.close()
