from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i in range(5):
   for k in ['4','8','12','16','24','32','48','64']:
    q.locator('#set').select_option(str(i));q.locator('#k').select_option(k);assert not q.locator('#vm').inner_text();q.locator('#run').click();assert q.locator('#v circle').count()==int(k) and q.locator('#r circle').count()==int(k)
  q.locator('#set').select_option('3');q.locator('#k').select_option('8');q.locator('#run').click()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'40 configs/equal budgets/stale/no overflow');q.close()
 b.close()
