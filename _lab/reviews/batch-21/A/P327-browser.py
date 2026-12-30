import sys,os,json,gzip
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads(gzip.decompress((p/'evidence/raw.json.gz').read_bytes()))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri());total=0
  for j,r in enumerate(rows):
   pg.locator('#sample').select_option(str(j))
   for key in ['source','median','kmeans']:
    expected=r['pixels'] if key=='source' else [r[key]['palette'][i] for i in r[key]['indices']]
    pix=pg.locator('#'+key).evaluate('(c)=>Array.from(c.getContext("2d").getImageData(0,0,c.width,c.height).data)')
    assert pix==[z for v in expected for z in v+[255]];total+=len(expected)
   assert pg.locator('#mp .swatch').count()==r['K'] and pg.locator('#kp .swatch').count()==r['K']
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  with pg.expect_download() as d:pg.locator('#download').click()
  assert Path(d.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert not errors and not net;print('Chrome',w,'all 30 actual presets',total,'RGBA pixels; swatches CSV byte-match/offline PASS')
  ctx.close()
 b.close()
