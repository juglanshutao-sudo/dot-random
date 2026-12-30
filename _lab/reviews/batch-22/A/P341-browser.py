import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);d=json.loads((p/'a-solutions.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for i,z in enumerate(d):
   pg.locator('#level').select_option(index=i)
   giv=z['l']['givens'];s=z['s'];rooms=z['l']['rooms']
   locked=next((j for j,v in enumerate(giv) if v),None)
   if locked is not None:
    pg.locator(f'[data-i="{locked}"]').click();pg.locator('[data-v="0"]').click();assert pg.locator(f'[data-i="{locked}"]').inner_text()==str(giv[locked])
   wrong=next(j for j,v in enumerate(giv) if not v)
   pg.locator(f'[data-i="{wrong}"]').click();pg.locator('[data-v="1"]').click();pg.locator('#undo').click();assert pg.locator(f'[data-i="{wrong}"]').inner_text()=='·'
   for _ in range(16):pg.locator('#hint').click()
   assert '完成' in pg.locator('#status').inner_text()
   assert list(map(int,pg.locator('[data-i]').all_text_contents()))==s
   pg.locator('#reset').click()
   for j,v in enumerate(s):
    if giv[j]:continue
    pg.locator(f'[data-i="{j}"]').click();pg.locator(f'[data-v="{v}"]').click()
   assert '完成' in pg.locator('#status').inner_text() and pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net;print('Chrome',w,'4 actual solutions hint/manual, locked clues, undo/reset, offline PASS')
  ctx.close()
 browser.close()
