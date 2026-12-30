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
  for bi,fo,n in [(5,.05,1),(.01,10,64),(5,10,64),(.01,.05,8)]:
   for id,v in [('Bi',bi),('Fo',fo),('N',n)]:
    pg.locator('#'+id).fill(str(v));assert not pg.locator('#stats').inner_text()
   pg.locator('#solve').click()
   assert ('未达' if n==1 else '达到') in pg.locator('#status').inner_text()
   assert len(pg.locator('#plot polyline').get_attribute('points').split())==301
   assert pg.locator('#roots tr').count()==min(n,8)
   assert pg.locator('#result tr').count()==3
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#short').click();assert '未达' in pg.locator('#status').inner_text()
  pg.locator('#N').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#status').inner_text() and not pg.locator('#plot').inner_html()
  pg.locator('#reset').click();assert pg.locator('#N').input_value()=='8'
  assert not errors and not net;print('Chrome',w,'min/max, truncated and converged, 301 pts/3 rows, stale, invalid/reset, bbox, offline PASS')
  ctx.close()
 b.close()
