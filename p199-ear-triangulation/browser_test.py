from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
p=Path(__file__).parent
rows=json.loads((p/'evidence/experiment.json').read_text())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for i in [0,4,16,17,24,30,39]:
   a.locator('#case').select_option(str(i+1));r=rows[i]
   for id,k in [('em','ear'),('fm','fan')]:
    for f,v in r[k].items():assert int(a.locator(f'#{id} [data-k="{f}"]').inner_text())==v
   assert a.locator('#ear polygon').count()==len(r['e'])+1
  with a.expect_download() as dl:a.locator('#export').click()
  assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS convex concave data, exact CSV, SVG geometry')
 b.close()
