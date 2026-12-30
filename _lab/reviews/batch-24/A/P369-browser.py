import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for N,S,seed in [(1,100,0),(256,20000,4294967295),(63,100,42)]:
   for id,v in [('N',N),('S',S),('seed',seed)]:pg.locator('#'+id).fill(str(v));assert not pg.locator('#stats').inner_text()
   pg.locator('#solve').click();assert str(N*S) in pg.locator('#status').inner_text()
   assert pg.locator('#table tr').count()==N+1 and pg.locator('#chart rect').count()==N+1
   vals=pg.locator('#table tr').evaluate_all('(xs)=>xs.map(e=>[+e.cells[0].textContent,+e.cells[1].textContent])')
   assert [x for x,y in vals]==list(range(-N,N+1,2)) and sum(y for x,y in vals)==S
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#seed').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#status').inner_text() and not pg.locator('#chart').inner_html()
  pg.locator('#reset').click();assert pg.locator('#N').input_value()=='63'
  assert not errors and not net;print('Chrome',w,'1/256 steps, 100/20000 samples, max seed/0, count parity/table/chart/bbox, stale/invalid/reset/offline PASS')
  ctx.close()
 browser.close()
