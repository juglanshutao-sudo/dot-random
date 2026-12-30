import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for vals in [(.01,.0001,5),(10,.05,5000),(10,.0001,7)]:
   for id,v in zip(['h','ratio','N'],vals):
    pg.locator('#'+id).fill(str(v));assert not pg.locator('#stats').inner_text()
   pg.locator('#solve').click();assert '均已捕获' in pg.locator('#status').inner_text()
   assert pg.locator('#table tr').count()==2 and pg.locator('#chart polyline').count()==3 and pg.locator('#chart circle').count()==2
   for z in pg.locator('#chart polyline').evaluate_all("(xs)=>xs.map(e=>e.getAttribute('points'))"):
    for x,y in (map(float,v.split(',')) for v in z.split()):assert 64.99<=x<=665.01 and 29.99<=y<=235.01
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#N').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#status').inner_text() and not pg.locator('#chart').inner_html()
  pg.locator('#reset').click();assert pg.locator('#N').input_value()=='20'
  assert not errors and not net;print('Chrome',w,'all min/max N5000, analytic/2 event paths, bbox/nonnegative, stale/invalid/reset/offline PASS')
  ctx.close()
 browser.close()
