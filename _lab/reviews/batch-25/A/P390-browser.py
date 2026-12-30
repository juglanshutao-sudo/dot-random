import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);paths=json.loads((p/'a-paths.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for n,path in enumerate(paths):
   pg.locator('#reset').click()
   for j,(v,i) in enumerate(path):
    pg.locator(f'#pool [data-v="{v}"]').click();assert '放置'in pg.locator('#status').inner_text()
    if j==0:pg.locator('#undo').click();assert '选一枚'in pg.locator('#status').inner_text();pg.locator(f'#pool [data-v="{v}"]').click()
    pg.locator(f'#board [data-i="{i}"]').click()
    assert pg.locator(f'#pool [data-v="{v}"].used').count()==1
    assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert ('获胜' if n<3 else '平局') in pg.locator('#status').inner_text()
   if n<3:assert pg.locator('#board .win').count()==4
   pg.locator('#undo').click();assert '放置'in pg.locator('#status').inner_text()
  assert not errors and not net;print('Chrome',w,'3 wins horizontal/vertical/diagonal and actual draw, choose/place phase undo, offline PASS')
  ctx.close()
 browser.close()
