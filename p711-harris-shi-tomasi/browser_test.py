from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for shape in ['square','edge']:
   q.select_option('#shape',shape)
   for angle in ['0','15','30','45']:
    q.select_option('#angle',angle)
    for noise in ['0','0.03','0.12']:
     q.select_option('#noise',noise);assert q.locator('#metrics tr').count()==2
  q.select_option('#shape','square');q.select_option('#angle','30');q.select_option('#noise','0.03');q.fill('#x','88');assert q.input_value('#x')=='31'
  with q.expect_download() as d:q.click('#download')
  assert d.value.suggested_filename=='corner-response.json'
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'24 scene selections, raw pixel bounds, JSON download');q.close()
 b.close()
