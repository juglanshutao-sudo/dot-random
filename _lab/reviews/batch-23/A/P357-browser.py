import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);d=json.loads((p/'a-solutions.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for i,z in enumerate(d):
   pg.locator('#level').select_option(index=i)
   pg.locator('[data-i="0"]').click();assert pg.locator('[data-i="0"].wet').count()==1
   pg.locator('#undo').click();assert not pg.locator('.wet').count()
   for _ in range(16):pg.locator('#hint').click()
   assert '完成' in pg.locator('#status').inner_text()
   assert [int(i)for i in pg.locator('[data-i].wet').evaluate_all('(xs)=>xs.map(e=>e.dataset.i)')]==[j for j,v in enumerate(z['w'])if v]
   pg.locator('#reset').click()
   for k in set(z['l']['rooms']):
    wet=[j for j,v in enumerate(z['w'])if v and z['l']['rooms'][j]==k]
    if wet:pg.locator(f'[data-i="{min(wet)}"]').click()
   assert '完成' in pg.locator('#status').inner_text() and pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net;print('Chrome',w,'4 actual water-room height solutions, hints/manual, undo/reset, offline PASS')
  ctx.close()
 browser.close()
