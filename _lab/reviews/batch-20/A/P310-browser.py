import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);paths=json.loads((p/'a-paths.json').read_text())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for i,path in enumerate(paths):
   pg.locator('#level').select_option(index=i)
   pg.locator(f'[data-i="{path[0]["move"]}"]').click();pg.locator('#undo').click()
   for z in path:
    legal=list(map(int,pg.locator('[data-i].legal').evaluate_all('(xs)=>xs.map(e=>e.dataset.i)')));assert legal==z['legal']
    wrong=next(j for j in range(16) if j not in legal);pg.locator(f'[data-i="{wrong}"]').click();assert list(map(int,pg.locator('[data-i].legal').evaluate_all('(xs)=>xs.map(e=>e.dataset.i)')))==legal
    pg.locator('#hint').click();assert int(pg.locator('[data-i].hint').get_attribute('data-i'))==z['move']
    assert pg.locator('#analysis').inner_text().endswith('='+str(z['value']))
    pg.locator(f'[data-i="{z["move"]}"]').click()
    for key,v in [('black',z['black']),('white',z['white'])]:
     assert sum(1<<int(i) for i in pg.locator('[data-i].'+key).evaluate_all('(xs)=>xs.map(e=>e.dataset.i)'))==v
    if z['passed']:assert '自动跳过' in pg.locator('#status').inner_text()
    assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert '终局' in pg.locator('#status').inner_text()
  assert not errors and not net;print('Chrome',w,'4 complete actual games, all legal/flip/score/hints/pass, undo/invalid, offline PASS')
  ctx.close()
 b.close()
