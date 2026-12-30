import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for a in ['1','2','4']:
   for h in ['1','1.5','2.5']:
    q.locator('#range').select_option(a);q.locator('#height').select_option(h);assert not q.locator('#result').inner_text();q.locator('#apply').click();assert q.locator('#w path').count()==19
  q.locator('#critical').click();assert '临界点' in q.locator('#status').inner_text();assert '1.00000' in q.locator('#result').inner_text()
  q.locator('#x').fill('999');q.locator('#apply').click();assert '范围' in q.locator('#status').inner_text();assert not q.locator('#result').inner_text()
  q.locator('#x').fill('0.7');q.locator('#y').fill('0.6');q.locator('#range').select_option('2');q.locator('#height').select_option('1.5');q.locator('#apply').click();z=q.locator('#z').bounding_box();q.locator('#z').click(position={'x':z['width']/2,'y':z['height']/2});assert float(q.locator('#x').input_value())<.05
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'9 ranges, critical, invalid, pointer/no overflow');q.close()
 b.close()
