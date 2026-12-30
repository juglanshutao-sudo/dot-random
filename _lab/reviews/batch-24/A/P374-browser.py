import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);paths=json.loads((p/'a-paths.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for i,path in enumerate(paths):
   pg.locator('#level').select_option(index=i)
   z=path[0];pg.locator(f'[data-i="{z["m"][0]}"]').click();pg.locator(f'[data-i="{z["m"][1]}"]').click();pg.locator('#undo').click()
   for z in path:
    a,b=z['m'];pg.locator(f'[data-i="{a}"]').click()
    assert pg.locator(f'[data-i="{b}"].legal').count()==1
    pg.locator(f'[data-i="{b}"]').click()
    for t,k in [(1,'red'),(2,'blue')]:
     ids=list(map(int,pg.locator('[data-i].'+k).evaluate_all('(xs)=>xs.map(e=>e.dataset.i)')))
     assert ids==[j for j,v in enumerate(z['q']['b'])if v==t]
    if z['q']['pass']:assert '自动跳过' in pg.locator('#status').inner_text()
   assert '终局' in pg.locator('#status').inner_text() and pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net;print('Chrome',w,'4×4/5×5 full actual independent games, clone/jump/infection board, pass when present, undo, terminal/offline PASS')
  ctx.close()
 browser.close()
