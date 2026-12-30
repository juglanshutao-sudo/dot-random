import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for x,y,q,s,t,a in [(1,1,0,0,'uniform','small'),(64,64,2000,4294967295,'gradient','large'),(64,1,100,0,'sparse','mixed'),(1,64,20,1,'uniform','small')]:
   for id,v in [('w',x),('h',y),('q',q),('seed',s)]:pg.locator('#'+id).fill(str(v));assert not pg.locator('#result').inner_text()
   pg.locator('#type').select_option(t);pg.locator('#area').select_option(a);pg.locator('#run').click()
   assert '查询 '+str(q)+'；逐项 一致' in pg.locator('#result').inner_text()
   assert pg.locator('#plot rect').count()==x*y+int(q>0)
   assert pg.locator('#table tr').count()==q+1
   vals=pg.locator('#table tr').evaluate_all('(xs)=>xs.slice(1).map(e=>[+e.cells[1].textContent,+e.cells[2].textContent,+e.cells[3].textContent])')
   assert all(a==b for _,a,b in vals) and sum(a for a,_,_ in vals)>=q
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#q').fill('');pg.locator('#run').click();assert '空' in pg.locator('#err').inner_text() and not pg.locator('#plot').inner_html()
  assert not errors and not net;print('Chrome',w,'0/2000 queries, 64²/rectangular/maxseed, all table row equality/first region, stale/invalid/offline PASS')
  ctx.close()
 browser.close()
