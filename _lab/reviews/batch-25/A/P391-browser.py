import sys,os,gzip,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads(gzip.decompress((p/'evidence/raw.json.gz').read_bytes()))
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000);total=0
  for i,r in enumerate(rows):
   pg.locator('#sample').select_option(str(i))
   for k in ['dart','bridson']:
    pts=pg.locator('#'+k+' circle[fill="#e2b47b"]').evaluate_all('(xs)=>xs.map(e=>[+e.getAttribute("cx"),+e.getAttribute("cy")])')
    assert len(pts)==len(r[k]['points'])
    for a,b in zip(pts,r[k]['points']):assert max(abs(v-(20+320*q))for v,q in zip(a,b))<1e-8
    assert pg.locator('#'+k+' clipPath rect').count()==1;total+=len(pts)
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  with pg.expect_download()as d:pg.locator('#download').click()
  assert Path(d.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert not errors and not net;print('Chrome',w,'24 actual presets both all',total,'accepted point coordinates, clip, CSV byte exact/offline PASS')
  ctx.close()
 browser.close()
