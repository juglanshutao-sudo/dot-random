import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for R,a,b,u,state in [(.1,1,3,.001,'已计算'),(100,2,1,.5,'临界'),(100,2,1,.95,'全反射'),(100,1.5,1.5,.95,'同折射率'),(10,1.5,1.5000000000000002,.95,'已计算')]:
   for id,v in [('R',R),('n1',a),('n2',b),('u',u)]:pg.locator('#'+id).fill(str(v));assert not pg.locator('#stats').inner_text()
   pg.locator('#solve').click();assert state in pg.locator('#status').inner_text()
   assert len(pg.locator('#diagram polyline').get_attribute('points').split())==81 and pg.locator('#table tr').count()==8
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#R').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#status').inner_text() and not pg.locator('#diagram').inner_html()
  pg.locator('#reset').click();assert pg.locator('#R').input_value()=='10'
  assert not errors and not net;print('Chrome',w,'transmission/TIR/critical/equal/near-equal, min/max, 8 rows/81 geometry/bbox, stale/invalid/reset/offline PASS')
  ctx.close()
 browser.close()
