from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for n in ['32','64']:
   for t in ['gradient','spots','bimodal','dark','constant']:
    for k in ['2','5','10']:
     q.locator('#n').select_option(n);q.locator('#type').select_option(t);q.locator('#p').select_option(k);assert q.locator('#csv').is_disabled();q.locator('#run').click();assert '完成' in q.locator('#status').inner_text();assert q.locator('#eq').evaluate('c=>c.width')==int(n)
     if t=='constant':assert q.locator('#om').inner_text()==q.locator('#em').inner_text()==q.locator('#sm').inner_text()
  q.locator('#type').select_option('spots');q.locator('#p').select_option('2');q.locator('#run').click()
  with q.expect_download() as dl:q.locator('#csv').click()
  assert Path(dl.value.path()).read_text().startswith('gray,original,equalized,stretched')
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'30 configs/constant/stale/CSV/no overflow');q.close()
 b.close()
