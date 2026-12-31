from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for opt in ['equilateral','obtuse','flat','right']:
   q.select_option('#preset',opt)
   if opt=='flat':assert '退化' in q.locator('#status').inner_text();assert q.locator('#metrics').inner_text()=='';continue
   assert '60.0000°' in q.locator('#metrics').inner_text() and q.locator('#diagram line').count()==6 and q.locator('#diagram polygon').count()==2
  q.fill('#cx','');assert '有限' in q.locator('#status').inner_text();q.fill('#cx','0');q.select_option('#preset','obtuse');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'three presets, six rays, 60 degrees, invalid/flat');q.close()
 b.close()
