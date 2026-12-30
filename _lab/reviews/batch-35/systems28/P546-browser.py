import os,sys,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]);assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for U,P,s in [(0,0,.3),(1,-3,.25),(0,6,.5),(-3,-6,.7),(3,-6,.5),(.5,0,1)]:
   for key,v in [('U',U),('P',P),('s',s)]:pg.locator('#'+key).fill(str(v))
   assert pg.locator('#metrics b').count()==0 and not pg.locator('#chart').inner_html() and not pg.locator('#rows').inner_html()
   pg.locator('#solve').click();vals=pg.locator('#metrics b').all_inner_texts()
   vel=lambda x: U*x+P*x*(1-x)
   tau=lambda x: U+P*(1-2*x)
   root=1+U/P if P else -1;stat=(U+P)/(2*P) if P else -1
   exp=[U/2+P/6,vel(s),'处处为零' if U==P==0 else root if 0<root<1 else '无内部点','处处为零' if U==P==0 else stat if 0<stat<1 else '无内部点']
   for x,y in zip(vals,exp):assert x==y if isinstance(y,str) else math.isclose(float(x),y,rel_tol=5.2e-5,abs_tol=1e-9),(x,y)
   pts=[0,s,1]+([root] if 0<root<1 else [])+([stat] if 0<stat<1 else [])
   for row,x in zip(pg.locator('#rows tr').all(),pts):
    cells=row.locator('td').all_inner_texts();assert math.isclose(float(cells[1]),vel(x),rel_tol=5.2e-5,abs_tol=1e-9) and math.isclose(float(cells[2]),tau(x),rel_tol=5.2e-5,abs_tol=1e-9)
   assert pg.locator('#chart polyline').count()==2
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#U').fill('4');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#zero').click();assert float(pg.locator('#metrics b').first.inner_text())==0
  pg.locator('#pure').click();assert math.isclose(float(pg.locator('#metrics b').first.inner_text()),.5)
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p546-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: 6 physical cases all metrics/rows, zero/pure/reset, stale/invalid, SVG, offline')
 b.close()
