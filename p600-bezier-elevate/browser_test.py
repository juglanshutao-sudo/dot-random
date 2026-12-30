from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i in ['0','1','2']:
   for k in ['1','2','3','5','7']:
    q.locator('#preset').select_option(i);q.locator('#k').select_option(k);assert not q.locator('#metrics').inner_text();q.locator('#run').click();assert '保持不变' in q.locator('#status').inner_text()
  q.locator('#point').select_option('1');q.locator('#x').fill('11');q.locator('#run').click();assert '0到10' in q.locator('#status').inner_text();q.locator('#x').fill('3');q.locator('#y').fill('4');q.locator('#run').click();q.locator('#t').fill('0.73');assert 't=0.73' in q.locator('#metrics').inner_text()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'15 configs/edit/parameter/stale/invalid/no overflow');q.close()
 b.close()
