from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for shape in ['step','box','stripes']:
   q.select_option('#shape',shape)
   for noise in ['0','0.05','0.15']:
    q.select_option('#noise',noise)
    for sigma in ['1','2']:
     q.select_option('#sigma',sigma)
     for r in ['0.04','0.12','0.35']:
      q.select_option('#range',r);assert q.locator('#metrics tr').count()==3 and q.locator('#chart polyline').count()==4
  q.select_option('#shape','step');q.select_option('#noise','0.15');q.select_option('#sigma','2');q.select_option('#range','0.12')
  with q.expect_download() as d:q.click('#download')
  assert d.value.suggested_filename=='bilateral-response.json' and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'54 comparisons, profile and export');q.close()
 b.close()
