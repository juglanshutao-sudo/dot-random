import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for n,init,cap in [(4,'uniform',1),(512,'ramp',200),(5,'uniform',100)]:
   pg.locator('#N').fill(str(n));assert not pg.locator('#stats').inner_text().strip()
   pg.locator('#initial').select_option(init);pg.locator('#cap').fill(str(cap))
   pg.locator('#solve').click();t=pg.locator('#status').inner_text();assert ('上限' if cap==1 else '阈值') in t
   shape=pg.locator('#shape polyline').last.get_attribute('points');assert len(shape.split())==n+1
   assert pg.locator('#result tr').count() in [2,3]
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#cap').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#status').inner_text() and not pg.locator('#shape').inner_html()
  pg.locator('#reset').click();assert pg.locator('#N').input_value()=='32';assert not errors and not net
  print('Chrome',w,'actual min/max, cap, edits cleared stale, invalid, reset, full shape/SVG boxes/offline PASS')
  ctx.close()
 b.close()
