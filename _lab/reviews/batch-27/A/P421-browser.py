import os,sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);levels=json.load(open(p/'levels.json'))
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for j,l in enumerate(levels):
   pg.locator('#level').select_option(str(j))
   for i,b in enumerate(l['sol']):
    if b:pg.locator('[data-cell="'+str(i)+'"]').click()
   assert '完成：' in pg.locator('#status').inner_text()
   pg.locator('#undo').click();assert '未完成' in pg.locator('#status').inner_text()
   pg.locator('#hint').click();assert '完成：' in pg.locator('#status').inner_text()
   pg.locator('#reset').click();assert '未完成' in pg.locator('#status').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net;print('Chrome',w,'all four actual manual solutions undo hint reset, offline no overflow PASS');ctx.close()
 browser.close()
