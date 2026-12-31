from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for shape in ['shadow','flat','bands']:
   q.select_option('#shape',shape)
   for noise in ['0','5','15']:
    q.select_option('#noise',noise)
    for grid in ['2','4']:
     q.select_option('#grid',grid)
     for f in ['2','4','8']:
      q.select_option('#factor',f);assert q.locator('#metrics tr').count()==3 and q.locator('#hist path').count()==2
  q.select_option('#shape','shadow');q.select_option('#noise','5');q.select_option('#grid','4');q.select_option('#factor','4')
  with q.expect_download() as d:q.click('#download')
  assert d.value.suggested_filename=='clahe-response.json' and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'54 comparisons, tile histogram, export');q.close()
 b.close()
