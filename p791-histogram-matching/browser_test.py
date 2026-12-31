from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for s in ['ramp','ties','bimodal','flat']:
   q.select_option('#source',s)
   for t in ['uniform','bright','twoPeaks','constant']:
    q.select_option('#target',t)
    for n in ['32','64']:
     q.select_option('#size',n);assert q.locator('#metrics tr').count()==3 and q.locator('#chart polyline').count()==4 and q.locator('#histogram path').count()==4
  q.select_option('#source','ties');q.select_option('#target','bright');q.select_option('#size','64')
  with q.expect_download() as d:q.click('#download')
  assert d.value.suggested_filename=='histogram-response.json' and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'32 distributions and JSON export');q.close()
 b.close()
