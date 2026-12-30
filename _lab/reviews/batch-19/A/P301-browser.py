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
  for n,bins,seed,typ in [(1,1,0,'boundary'),(20000,256,4294967295,'skew'),(128,32,7,'multi')]:
   for id,v in [('n',n),('b',bins),('seed',seed)]:
    pg.locator('#'+id).fill(str(v));assert not pg.locator('#result').inner_text().strip()
   pg.locator('#type').select_option(typ)
   pg.locator('#run').click();assert pg.locator('#table tr').count()==4
   assert pg.locator('#plot rect').count()==bins
   assert str(n) in pg.locator('#result').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#n').fill('');pg.locator('#run').click();assert '空' in pg.locator('#err').inner_text() and not pg.locator('#plot').inner_html()
  assert not errors and not net
  print('Chrome',w,'min,max, valid seed0/max, four edits stale, 256 bars, 3 rows, bbox, invalid, offline PASS')
  ctx.close()
 b.close()
