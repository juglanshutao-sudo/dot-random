import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for R,q,N in [(2,2,4),(200,-40,4096),(200,0,4),(200,39.99999999999999,4)]:
   for id,v in [('ratio',R),('q',q),('N',N)]:pg.locator('#'+id).fill(str(v));assert not pg.locator('#stats').inner_text()
   pg.locator('#solve').click()
   assert ('Nyquist' if abs(q)>=N/2 else '已完成')in pg.locator('#status').inner_text()
   assert pg.locator('#table tr').count()==3
   assert pg.locator('#chart polyline').count()==3
   assert all(len(z.split())==401 for z in pg.locator('#chart polyline').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("points"))'))
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#N').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#status').inner_text() and not pg.locator('#chart').inner_html()
  pg.locator('#reset').click();assert pg.locator('#N').input_value()=='16'
  assert not errors and not net;print('Chrome',w,'q0/±40/q near integer, N4096/4, Nyquist warning, chart 3×401 points/bbox, stale/invalid/reset/offline PASS')
  ctx.close()
 browser.close()
