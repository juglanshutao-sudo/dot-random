from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for t in ['0','15','20','30','45','60','75','90']:
   for noise in ['0','2','8']:
    q.locator('#deg').select_option(t);q.locator('#noise').select_option(noise);q.locator('#width').select_option('.6');assert q.locator('#csv').is_disabled();q.locator('#run').click();assert '完成' in q.locator('#status').inner_text()
  q.locator('#seed').select_option('19');q.locator('#width').select_option('1.5');q.locator('#run').click()
  with q.expect_download() as dl:q.locator('#csv').click()
  assert Path(dl.value.path()).read_text().startswith('pixel,sobel_gx')
  q.locator('#deg').select_option('20');q.locator('#noise').select_option('8');q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'24 configs/width/seed/stale/CSV/no overflow');q.close()
 b.close()
