from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for n in ['16','32','64']:
   q.select_option('#n',n)
   for k in ['0','1','2','3']:
    q.select_option('#kind',k)
    for r in ['1','2','3','4']:
     q.select_option('#r',r);assert f'方差 {int(r)*(int(r)+1):.6f}' in q.locator('#metrics').inner_text();assert q.locator('#g').get_attribute('width')==n
  with q.expect_download() as d:q.click('#export')
  assert d.value.suggested_filename=='filter.csv';q.select_option('#n','32');q.select_option('#kind','2');q.select_option('#r','2');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'48 modes, CSV');q.close()
 b.close()
