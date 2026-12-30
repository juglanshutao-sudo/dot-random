import json,sys,os,gzip,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads(gzip.decompress((p/'evidence/raw.json.gz').read_bytes()))
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri());total=0
  for i,r in enumerate(rows):
   pg.locator('#sample').select_option(str(i))
   for k in ['clean','noisy','median','mean']:
    pix=pg.locator('#'+k).evaluate('(c)=>Array.from(c.getContext("2d").getImageData(0,0,c.width,c.height).data)')
    assert pix==[q for v in r[k] for q in [math.floor(v+.5)]*3+[255]];total+=len(pix)//4
   assert str(len(r['mask']))+'/256' in pg.locator('#state').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  with pg.expect_download() as d:pg.locator('#download').click()
  assert Path(d.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert not errors and not net;print('Chrome',w,'48 actual presets',total,'canvas RGBA pixels, masks and CSV exact, offline PASS')
  ctx.close()
 browser.close()
