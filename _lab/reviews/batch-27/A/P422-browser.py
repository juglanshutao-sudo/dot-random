import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  def tap(i):pg.locator('[data-cell="'+str(i)+'"]').click()
  for i in [0,3,1,4,2]:tap(i)
  assert '玩家1胜' in pg.locator('#status').inner_text()
  pg.locator('#undo').click();assert '放棋' in pg.locator('#status').inner_text()
  pg.locator('#reset').click()
  for i in [0,1,2,3,4,8]:tap(i)
  assert '移棋' in pg.locator('#status').inner_text()
  tap(0);tap(6);assert pg.locator('[data-cell="0"]').inner_text()=='●' # invalid nonadjacent.
  for i,j in [(2,5),(3,6),(5,2),(6,3)]*2:tap(i);tap(j)
  assert '三次重复和局' in pg.locator('#status').inner_text()
  pg.locator('#undo').click();assert '移棋' in pg.locator('#status').inner_text();tap(6);tap(3);assert '三次重复和局' in pg.locator('#status').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net;print('Chrome',w,'placement win, undo/reset, illegal slide, repetition draw/undo/replay, offline PASS');ctx.close()
 browser.close()
