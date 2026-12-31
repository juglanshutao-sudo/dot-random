from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for shape in ['strokes','blocks']:
   q.select_option('#shape',shape)
   for grade in ['0','80','140']:
    q.select_option('#grade',grade)
    for noise in ['0','12','28']:
     q.select_option('#noise',noise)
     for window in ['9','15','25']:
      q.select_option('#window',window);assert q.locator('#metric tr').count()==2 and 'Otsu' in q.locator('#threshold').inner_text()
  q.select_option('#shape','strokes');q.select_option('#grade','140');q.select_option('#noise','12');q.select_option('#window','15')
  with q.expect_download() as d:q.click('#download')
  assert d.value.suggested_filename=='segmentation-response.json' and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'54 comparisons, export');q.close()
 b.close()
