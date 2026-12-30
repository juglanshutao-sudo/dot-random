import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for n,m,s,mode in [(1,1,0,'sorted'),(100,1000,4294967295,'sorted'),(100,1000,0,'hot')]:
   for id,v in [('n',n),('m',m),('seed',s)]:pg.locator('#'+id).fill(str(v));assert not pg.locator('#result').inner_text()
   pg.locator('#mode').select_option(mode);pg.locator('#go').click()
   assert pg.locator('#table tr').count()==m+1
   z=pg.locator('#table tr').evaluate_all('(xs)=>xs.slice(1).map(e=>Array.from(e.cells).map(x=>+x.textContent))')
   assert all(a==g and d==c-1 and 1<=f<=n for a,b,c,d,e,f,g in z)
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#n').fill('');pg.locator('#go').click();assert '空' in pg.locator('#err').inner_text() and not pg.locator('#result').inner_text()
  assert not errors and not net;print('Chrome',w,'1/100 nodes, 1/1000 queries, max seed, all root/count/height rows & SVG bbox, stale/invalid/offline PASS')
  ctx.close()
 browser.close()
