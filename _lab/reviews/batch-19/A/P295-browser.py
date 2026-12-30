import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/raw.json').read_text())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for i,r in enumerate(rows):
   pg.locator('#sample').select_option(str(i))
   for k in ['uniform','disk']:
    dots=pg.locator(f'#{k} circle[fill="#1d6e70"]').evaluate_all('(xs)=>xs.map(e=>[+e.getAttribute("cx"),+e.getAttribute("cy")])')
    assert len(dots)==len(r[k]['points'])
    for a,z in zip(dots,r[k]['points']):
     assert max(abs(a[j]-(20+260*z[j])) for j in [0,1])<1e-10
    assert pg.locator(f'#{k} clipPath rect').count()==1
   assert ('等样本数' if r['disk']['success'] else '不能成对比较') in pg.locator('#state').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  with pg.expect_download() as d:pg.locator('#download').click()
  assert Path(d.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert not errors and not net;print('Chrome',w,'all 36 presets, every rendered point coordinate and clip, state, actual CSV, offline PASS')
  ctx.close()
 b.close()
