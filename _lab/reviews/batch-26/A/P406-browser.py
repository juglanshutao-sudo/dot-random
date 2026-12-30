import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads((p/'a-paths.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for c in rows:
   pg.locator('#size').select_option(str(c['n']))
   a,b=c['edges'][0];pg.locator(f'[data-edge="{a},{b}"]').click();pg.locator('#undo').click();assert not pg.locator('.edge.p1,.edge.p2').count()
   for z in c['trace']:
    a,b=z['edge'];pg.locator(f'[data-edge="{a},{b}"]').click()
    for t in [1,2]:
     e=pg.locator(f'.edge.p{t}').evaluate_all('(xs)=>xs.map(e=>e.dataset.edge)')
     assert set(e)=={k for k,v in z['edges'].items()if v==t}
     assert pg.locator(f'.box.p{t}').count()==sum(v==t for v in z['boxes'].values())
    if len(z['boxes'])<c['n']**2:assert f'玩家{z["turn"]}行动'in pg.locator('#status').inner_text()
   assert '终局' in pg.locator('#status').inner_text() and pg.evaluate('document.documentElement.scrollWidth')<=w
   pg.locator('#undo').click();assert '行动'in pg.locator('#status').inner_text()
  assert not errors and not net;print('Chrome',w,'2/3/4 complete actual games including double claim, DOM edges/score/turn extra turn/undo, offline PASS')
  ctx.close()
 browser.close()
