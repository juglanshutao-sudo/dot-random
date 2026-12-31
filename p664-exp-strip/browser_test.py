from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for k in ['0','1','2','3']:
   q.locator('#mode').select_option(k);assert q.locator('#z path').count()==18;assert q.locator('#w path').count()==19
  q.locator('#twin').click();assert '2 个同像' in q.locator('#status').inner_text();assert q.locator('#z circle').count()==2
  q.locator('#x').fill('9');assert not q.locator('#metrics').inner_text();q.locator('#run').click();assert '必须' in q.locator('#status').inner_text();q.locator('#twin').click()
  q.locator('#z').click(position={'x':q.locator('#z').bounding_box()['width']/2,'y':q.locator('#z').bounding_box()['height']/2});assert '已映射' in q.locator('#status').inner_text()
  q.locator('#twin').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'4 domains/twins/stale/invalid/pointer/no overflow');q.close()
 b.close()
