import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/raw.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for i,g in enumerate(rows):
   pg.locator('#sample').select_option(str(i))
   for j,k in enumerate(('initial','bary','median','optimal')):
    panel=pg.locator('#grid .panel').nth(j)
    assert str(g[k]['count'])+' 对' in panel.locator('h2').inner_text()
    order=g[k]['order'];assert panel.locator('svg text').all_text_contents()[1::2]==['R'+str(a) for a in order]
    expected=['M40 '+str(25+40*a)+'L280 '+str(25+40*order.index(b)) for a,b in g['edges']]
    assert panel.locator('svg path').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("d"))')==expected
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  with pg.expect_download() as d:pg.locator('#download').click()
  assert Path(d.value.path()).read_bytes()==(p/'evidence/metrics.csv').read_bytes()
  assert not errors and not net;print('Chrome',w,'18 cases all displayed four orders/counts and exact SVG edge segments, CSV byte equal, offline PASS');ctx.close()
 browser.close()
