import sys,os,json,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/raw.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for r in rows:
   pg.locator('#case').select_option(str(r['id']-1));pg.locator('#n').select_option(str(r['n']))
   for k in ['truth','estimate']:
    fills=pg.locator('#'+k+' rect').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("fill"))')
    import math
    assert fills==[f'rgb(44,{math.floor(48+v*190+.5)},{math.floor(64+v*130+.5)})'for v in r[k]]
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  with pg.expect_download()as d:pg.locator('#save').click()
  assert Path(d.value.path()).read_text().strip()==(p/'evidence/metrics.csv').read_text().strip()
  assert not errors and not net;print('Chrome',w,'all48 actual presets and all24576 cell fills, CSV full, offline PASS')
  ctx.close()
 browser.close()
