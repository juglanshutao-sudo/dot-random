import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads((p/'a-solutions.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for i,r in enumerate(rows):
   pg.locator('#level').select_option(str(i));pg.locator('[data-cell="0"]').click();pg.locator('#undo').click();assert not pg.locator('[data-cell].plus').count()
   for _ in range(8):pg.locator('#hint').click()
   assert '完成：'in pg.locator('#status').inner_text()
   pg.locator('#reset').click()
   for (a,b),v in zip(r['pairs'],r['sol']):
    for _ in range(1 if v==1 else 2 if v==-1 else 0):pg.locator(f'[data-cell="{a}"]').click()
    for c,s in [(a,v),(b,-v)]:
     assert pg.locator(f'[data-cell="{c}"]').inner_text()[0]==('+'if s>0 else '−'if s<0 else '·')
   assert '完成：'in pg.locator('#status').inner_text() and pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net;print('Chrome',w,'four actual hint & manual domino polarity cycles, undo/reset, offline PASS')
  ctx.close()
 browser.close()
