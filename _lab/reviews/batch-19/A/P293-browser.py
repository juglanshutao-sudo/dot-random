import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);sol=json.loads((p/'a-solutions.json').read_text())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for i,edges in enumerate(sol):
   pg.locator('#level').select_option(index=i)
   wrong=next(j for j in range(24) if j not in edges)
   pg.locator(f'[data-i="{wrong}"]').click();assert pg.locator(f'[data-i="{wrong}"].on').count()==1
   pg.locator('#undo').click();assert not pg.locator('.on').count()
   pg.locator(f'[data-i="{wrong}"]').click()
   for _ in range(25):
    pg.locator('#hint').click()
    if '完成' in pg.locator('#status').inner_text():break
   assert '完成' in pg.locator('#status').inner_text()
   assert sorted(map(int,pg.locator('[data-i].on').evaluate_all('(xs)=>xs.map(e=>e.dataset.i)')))==edges
   pg.locator('#reset').click()
   for j in edges:pg.locator(f'[data-i="{j}"]').click()
   assert '完成' in pg.locator('#status').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net
  print('Chrome',w,'four independent solutions, actual hint repairs wrong edge, undo/reset, all wins; offline PASS')
  ctx.close()
 b.close()
