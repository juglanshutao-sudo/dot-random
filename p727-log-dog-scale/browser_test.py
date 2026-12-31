from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for shape in ['blob2','blob35','edge','flat']:
   q.select_option('#shape',shape)
   for s in ['1','1.5','2','2.5','3.5','4']:
    q.select_option('#sigma',s)
    for k in ['1.1','1.6']:
     q.select_option('#ratio',k);assert q.locator('#sweep tr').count()==6 and 'RMSE' in q.locator('#metrics').inner_text()
  q.select_option('#shape','blob35');q.select_option('#sigma','3.5');q.select_option('#ratio','1.6')
  with q.expect_download() as d:q.click('#download')
  assert d.value.suggested_filename=='scale-response.json' and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'48 combinations, curve/table, download');q.close()
 b.close()
