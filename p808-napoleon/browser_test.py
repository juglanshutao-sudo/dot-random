from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for opt in ['acute','obtuse','equilateral','flat','right']:
   q.select_option('#preset',opt)
   if opt=='flat':assert '退化' in q.locator('#status').inner_text();continue
   if opt=='equilateral':assert '重合' in q.locator('#status').inner_text()
   assert '外−内−原=' in q.locator('#metrics').inner_text()
  q.select_option('#show','outer');assert q.locator('#diagram polygon').count()==5;q.select_option('#show','both');assert q.locator('#diagram polygon').count()==9
  q.fill('#cx','');assert '有限' in q.locator('#status').inner_text();q.fill('#cx','0');q.select_option('#preset','obtuse');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'five presets, inner collapse, toggle, invalid input');q.close()
 b.close()
