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
  for v in [(1,1,2,3,-3,3,20,10),(10,10,1,-3,2,1,20,10000),(2,3,4,.001,0,0,.1,10)]:
   for id,z in zip(['i1','i2','i3','w1','w2','w3','T','N'],v):
    pg.locator('#'+id).fill(str(z));assert not pg.locator('#stats').inner_text()
   pg.locator('#solve').click()
   assert pg.locator('#table tr').count()==2
   assert pg.locator('#chart polyline').count()==4 and pg.locator('#omega polyline').count()==3
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#axis').click();assert '已运行' in pg.locator('#status').inner_text()
  pg.locator('#w1').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#status').inner_text() and not pg.locator('#chart').inner_html()
  pg.locator('#reset').click();assert pg.locator('#N').input_value()=='100'
  assert not errors and not net
  print('Chrome',w,'extreme legal inputs/10000 steps, stationary axis, 8 stale edits, invalid/reset, bbox/offline PASS')
  ctx.close()
 b.close()
