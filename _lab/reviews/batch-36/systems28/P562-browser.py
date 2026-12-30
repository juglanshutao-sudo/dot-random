import os,sys,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]);assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for vals in [(800,1000,2000,.6,.4,.9,1.2),(100,1500,1500,0,2,.1,2),(1500,100,3000,2,0,2,.1),(1000,1000,2000,0,0,1,1),(123.4,1357.2,2056.4,.012,.421,.735,1.2)]:
   for key,v in zip(['a','b','c','ha','hb','zl','zr'],vals):pg.locator('#'+key).fill(str(v))
   assert pg.locator('#metrics b').count()==0 and not pg.locator('#chart').inner_html() and not pg.locator('#rows').inner_html()
   pg.locator('#solve').click();a0,b0,c,ha,hb,zl,zr=vals;du=[9.81*a0*ha,9.81*c*zl,-9.81*c*zr,-9.81*b0*hb];dp=sum(du);expect=[dp,-dp,du[0]+du[1],0]
   for x,y in zip(pg.locator('#metrics b').all_inner_texts(),expect):assert math.isclose(float(x),y,rel_tol=0,abs_tol=.00051),(x,y)
   p0=0
   for row,x in zip(pg.locator('#rows tr').all(),du):
    p0+=x;cells=row.locator('td').all_inner_texts();assert math.isclose(float(cells[1]),x,abs_tol=.00051) and math.isclose(float(cells[2]),p0,abs_tol=.00051)
   assert pg.locator('#chart path').count()==1
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#c').fill('1000');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p562-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: five pressure configurations, all metrics and rows, signed/zero/stale/invalid/reset, SVG/overflow/offline')
 b.close()
