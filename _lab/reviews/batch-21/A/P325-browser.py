import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);sol=json.loads((p/'a-solutions.json').read_text())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for i,soln in enumerate(sol):
   pg.locator('#level').select_option(index=i)
   pg.locator('[data-i="0"]').click();pg.locator(f'[data-v="{soln[0]%4+1}"]').click();pg.locator('#undo').click();assert pg.locator('[data-i="0"]').inner_text()=='·'
   for _ in range(16):pg.locator('#hint').click()
   assert '完成' in pg.locator('#status').inner_text()
   assert list(map(int,pg.locator('[data-i]').all_text_contents()))==soln
   pg.locator('#reset').click()
   for i,v in enumerate(soln):pg.locator(f'[data-i="{i}"]').click();pg.locator(f'[data-v="{v}"]').click()
   assert '完成' in pg.locator('#status').inner_text() and pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net;print('Chrome',w,'4 complete independent manual/hint solutions, undo/reset, offline PASS')
  ctx.close()
 b.close()
