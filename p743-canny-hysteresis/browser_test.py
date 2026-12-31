from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for shape in ['step','circle','slant']:
   q.select_option('#shape',shape)
   for noise in ['0','0.05','0.12']:
    q.select_option('#noise',noise)
    for high in ['0.10','0.18','0.25']:
     q.select_option('#high',high);assert q.locator('#metrics tr').count()==2 and '新增' in q.locator('#added').inner_text()
  q.select_option('#shape','circle');q.select_option('#noise','0.05');q.select_option('#high','0.18')
  with q.expect_download() as d:q.click('#download')
  assert d.value.suggested_filename=='hysteresis-response.json' and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'27 combinations and JSON export');q.close()
 b.close()
