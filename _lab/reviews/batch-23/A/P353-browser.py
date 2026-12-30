import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for vals in [(.1,20,.01,-10,4),(10,0,.01,10,10000),(10,-20,10,0,10000),(.1,-20,.01,1e-6,10000)]:
   for id,v in zip(['L','x','r','I','N'],vals):pg.locator('#'+id).fill(str(v));assert not pg.locator('#stats').inner_text()
   pg.locator('#solve').click();assert '均已计算' in pg.locator('#status').inner_text()
   assert pg.locator('#table tr').count()==2
   if vals[3]==0:assert '未定义' in pg.locator('#chart').text_content()
   else:assert pg.locator('#chart polyline').count()==2
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#I').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#status').inner_text() and not pg.locator('#diagram').inner_html()
  pg.locator('#reset').click();assert pg.locator('#N').input_value()=='32'
  assert not errors and not net;print('Chrome',w,'far-field and near field, sign/zero/microamp, N10000, SVG bbox, stale/invalid/reset/offline PASS')
  ctx.close()
 browser.close()
