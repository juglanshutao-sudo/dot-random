from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for n in ['16','24','32']:
   for t in ['cross','ring','two','diagonal','edge','tiny']:
    q.locator('#n').select_option(n);q.locator('#type').select_option(t);assert not q.locator('#zm').inner_text();q.locator('#run').click();assert '轮次' in q.locator('#status').inner_text();q.locator('#step').fill('0');assert q.locator('#om').inner_text()==q.locator('#zm').inner_text();q.locator('#next').click();assert '轮次 1' in q.locator('#status').inner_text();assert q.locator('#gh').evaluate('c=>c.width')==int(n)
  q.locator('#type').select_option('ring');q.locator('#n').select_option('24');q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'18 configs/round control/stale/edges/no overflow');q.close()
 b.close()
