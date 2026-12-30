from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i in range(6):
   if i:
    q.locator('#sel').select_option(str(i));assert q.locator('#csv').is_disabled();assert not q.locator('#metrics').inner_text()
   q.locator('#run').click();assert '完成' in q.locator('#status').inner_text();assert q.locator('#plot path').count()>5
  with q.expect_download() as dl:q.locator('#csv').click()
  assert Path(dl.value.path()).read_text().startswith('interval,x,natural,pchip')
  q.locator('#sel').select_option('0');q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'6 datasets/stale/CSV/no-overflow')
  q.close()
 b.close()
