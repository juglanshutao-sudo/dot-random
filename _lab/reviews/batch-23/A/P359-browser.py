import sys,os,json
from pathlib import Path
from fractions import Fraction
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/raw.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  inds=list(range(0,216,9))+list(range(216,228))
  for i in inds:
   r=rows[i];pg.locator('#sample').select_option(str(i));l=r['line']
   for k in ['cs','lb']:
    rect=pg.locator('#'+k+' rect');scale=float(rect.get_attribute('width'))/10;ox=float(rect.get_attribute('x'));oy=float(rect.get_attribute('y'))+8*scale
    pts=pg.locator('#'+k+' circle[fill="#e9aa67"]')
    if r['truth'] is None:assert pts.count()==0
    else:
     assert pts.count()==2
     for j,z in enumerate(r['truth']):
      t=Fraction(*z);x=l[0]+(l[2]-l[0])*t;y=l[1]+(l[3]-l[1])*t
      assert abs(float(pts.nth(j).get_attribute('cx'))-(ox+float(x)*scale))<1e-8
      assert abs(float(pts.nth(j).get_attribute('cy'))-(oy-float(y)*scale))<1e-8
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  with pg.expect_download() as d:pg.locator('#download').click()
  assert Path(d.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert not errors and not net;print('Chrome',w,'36 actual presets all 12 edge cases, both algorithm SVG endpoint exact, actual CSV, offline PASS')
  ctx.close()
 browser.close()
