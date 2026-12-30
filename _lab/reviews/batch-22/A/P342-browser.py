import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);path=json.loads((p/'a-path.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for mode in [0,1]:
   pg.locator('#level').select_option(index=mode)
   for t,i,win in path:
    pg.locator('#hint').click()
    assert int(pg.locator('[data-i].hint').get_attribute('data-i'))==i
    assert ('当前可胜' if win else '当前必败') in pg.locator('#analysis').inner_text()
    if mode==1 and t==2:
     pg.locator(f'[data-i="{i}"]').click();assert pg.locator(f'[data-i="{i}"].blue').count()==0
     pg.locator('#ai').click()
    else:pg.locator(f'[data-i="{i}"]').click()
    assert pg.locator(f'[data-i="{i}"].'+('red' if t==1 else 'blue')).count()==1
    assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert '获胜' in pg.locator('#status').inner_text()
   pg.locator('#undo').click();assert '回合' in pg.locator('#status').inner_text()
  pg.locator('#level').select_option(index=2);assert pg.locator('#hint').is_disabled() and pg.locator('#ai').is_disabled()
  for i in [0,4,1,5,2,6,3]:pg.locator(f'[data-i="{i}"]').click()
  assert '红方获胜' in pg.locator('#status').inner_text() and pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net;print('Chrome',w,'3×3 actual optimal AI/manual, undo, 4×4 actual red connection, no overflow/offline PASS')
  ctx.close()
 browser.close()
