from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri())
  for i in range(30):
   a.locator('#sample').select_option(str(i));assert 'MSE' in a.locator('#state').inner_text();assert a.locator('#mp .swatch').count()==a.locator('#kp .swatch').count()
  with a.expect_download() as down:a.locator('#download').click()
  assert Path(down.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  a.locator('#sample').select_option('14');a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS 30 samples, identical CSV')
 b.close()
