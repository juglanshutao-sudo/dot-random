from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  assert q.locator('#results tr').count()==4 and 'K=6.0000' in q.locator('#identities').inner_text()
  for opt in ['acute','obtuse','flat','right']:
   q.select_option('#preset',opt)
   assert q.locator('#results tr').count()==(0 if opt=='flat' else 4)
  q.fill('#cx','');assert '坐标' in q.locator('#warning').inner_text();q.fill('#cx','0')
  q.select_option('#show','1');assert q.locator('#svg circle').count()==8
  q.select_option('#show','all');assert q.locator('#svg circle').count()==23
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'presets, degeneration, empty input, circle selection');q.close()
 b.close()
