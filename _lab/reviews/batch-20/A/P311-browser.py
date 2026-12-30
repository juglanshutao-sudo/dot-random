import sys,os,json,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/raw.json').read_text())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  total=0
  for i,r in enumerate(rows):
   pg.locator('#sample').select_option(str(i))
   for k in ['source','truth','nearest','area']:
    pix=pg.locator('#'+k).evaluate('(c)=>Array.from(c.getContext("2d").getImageData(0,0,c.width,c.height).data)')
    assert len(pix)==len(r[k])*4
    for j,v in enumerate(r[k]):
     z=math.floor(v*255+.5);assert pix[4*j:4*j+4]==[z,z,z,255]
    total+=len(r[k])
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  with pg.expect_download() as d:pg.locator('#download').click()
  assert Path(d.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert not errors and not net;print('Chrome',w,'all 24 actual selections',total,'canvas pixels, CSV byte-match, offline PASS')
  ctx.close()
 b.close()
