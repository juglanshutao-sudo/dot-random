from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for k in range(11):
   q.locator('#k').fill(str(k));assert q.locator('#plot polygon').first.get_attribute('points').count(' ')+1==6*2**k;assert str(6*2**k)+' 边' in q.locator('#metrics').inner_text()
  assert q.locator('#next').is_disabled();q.locator('#prev').click();assert q.locator('#k').input_value()=='9';q.locator('#historical').click();assert '96 边' in q.locator('#metrics').inner_text();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.locator('#k').fill('1');q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'11 rounds/actual polygon vertex count/prev/96/no overflow');q.close()
 b.close()
