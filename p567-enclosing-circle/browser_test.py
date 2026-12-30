from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for n in ['1','2','8','16','24']:
   for t in ['random','line','duplicate','cluster']:
    q.locator('#n').select_option(n);q.locator('#type').select_option(t);assert not q.locator('#metrics').inner_text();q.locator('#run').click();assert '完成' in q.locator('#status').inner_text()
  q.locator('#seed').fill('-1');q.locator('#run').click();assert not q.locator('#metrics').inner_text()
  q.locator('#seed').fill('7');q.locator('#type').select_option('random');q.locator('#n').select_option('16');q.locator('#order').fill('11');q.locator('#run').click();assert q.locator('#plot circle').count()==20
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'20 configs/stale/invalid/order/no overflow');q.close()
 b.close()
