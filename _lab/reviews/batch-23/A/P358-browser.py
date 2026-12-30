import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);path=json.loads((p/'a-path.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for mode in [0,1]:
   pg.locator('#level').select_option(index=mode)
   for z in path:
    assert list(map(int,pg.locator('[data-i].legal').evaluate_all('(xs)=>xs.map(e=>e.dataset.i)')))==z['moves']
    pg.locator('#hint').click();assert int(pg.locator('[data-i].hint').get_attribute('data-i'))==z['j']
    if mode==1 and z['t']==2:pg.locator('#ai').click()
    else:
     pg.locator(f'[data-i="{z["j"]}"]').click();assert '移除' in pg.locator('#status').inner_text()
     assert list(map(int,pg.locator('[data-i].legal').evaluate_all('(xs)=>xs.map(e=>e.dataset.i)')))==z['blocks']
     pg.locator('#undo').click();assert '移动' in pg.locator('#status').inner_text()
     pg.locator(f'[data-i="{z["j"]}"]').click();pg.locator(f'[data-i="{z["k"]}"]').click()
    assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert '获胜' in pg.locator('#status').inner_text()
   pg.locator('#undo').click();assert '移动' in pg.locator('#status').inner_text()
  pg.locator('#level').select_option(index=2);assert pg.locator('#hint').is_disabled()
  for _ in range(16):
   if '获胜' in pg.locator('#status').inner_text():break
   pg.locator('[data-i].legal').first.click();pg.locator('[data-i].legal').first.click()
  assert '获胜' in pg.locator('#status').inner_text()
  assert not errors and not net;print('Chrome',w,'3×3 AI/manual full optimal games, both phase legal sets, pending/whole undo, 4×4 terminal, offline PASS')
  ctx.close()
 browser.close()
