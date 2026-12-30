import json,sys,os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/raw.json').read_text())
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for j,r in enumerate(rows):
   pg.locator('#sample').select_option(str(j))
   x=[q[0]for q in r['p']]+[r['q'][0]];y=[q[1]for q in r['p']]+[r['q'][1]];s=min(300/max(1,max(x)-min(x)),250/max(1,max(y)-min(y)));cx=(max(x)+min(x))/2;cy=(max(y)+min(y))/2
   for k in ['uniform','bounded']:
    t=r[k]['t'];v=[sum(math.comb(3,i)*t**i*(1-t)**(3-i)*r['p'][i][a]for i in range(4)) for a in [0,1]]
    a=pg.locator('#'+k+' circle[fill="#e9ad6c"]');assert abs(float(a.get_attribute('cx'))-(180+(v[0]-cx)*s))<1e-9 and abs(float(a.get_attribute('cy'))-(160-(v[1]-cy)*s))<1e-9
    assert pg.locator('#'+k+' circle').count()==3
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  with pg.expect_download() as d:pg.locator('#download').click()
  assert Path(d.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert not errors and not net;print('Chrome',w,'all 36 actual curve presets, both nearest point SVG coordinates, real CSV, offline PASS')
  ctx.close()
 browser.close()
