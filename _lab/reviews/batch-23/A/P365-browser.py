import sys,os,re
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for m,n,s,pr,t in [(1,1,0,0,'uniform'),(64,64,4294967295,1,'uniform'),(1,64,0,1,'band'),(64,1,1,.4,'cluster')]:
   for id,v in [('m',m),('n',n),('seed',s),('p',pr)]:pg.locator('#'+id).fill(str(v));assert not pg.locator('#result').inner_text()
   pg.locator('#type').select_option(t);pg.locator('#run').click()
   assert pg.locator('#plot rect').count()==m*n and '逐项输出 一致' in pg.locator('#result').inner_text()
   rects=pg.locator('#plot rect').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("fill"))');nnz=sum(x!='#edf4f2' for x in rects)
   assert f'非零 {nnz} / {m*n}' in pg.locator('#result').inner_text()
   for row in pg.locator('#rows tr').all_text_contents()[1:]:pass
   assert pg.locator('#rows tr').count()==m+1
   rr=pg.locator('#rows tr').evaluate_all('(xs)=>xs.slice(1).map(e=>[e.cells[1].textContent,e.cells[2].textContent])');assert all(a==b for a,b in rr)
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#m').fill('');pg.locator('#run').click();assert '空' in pg.locator('#err').inner_text() and not pg.locator('#plot').inner_html()
  assert not errors and not net;print('Chrome',w,'64²/rectangular/zero/full/rate edges, colors and row outputs/long CSR, stale/invalid/offline PASS')
  ctx.close()
 browser.close()
