from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for k in ['acute','obtuse','right','eq','flat']:
   q.click('[data-p='+k+']');s=q.locator('#status').inner_text();assert ('共线' if k=='flat' else '等边' if k=='eq' else '成功') in s
  assert q.locator('#plot circle').count()==0;q.click('[data-p=acute]');q.locator('#x2').fill('');assert '有效' in q.locator('#status').inner_text() and q.locator('#metrics').inner_text()=='';q.locator('#x2').fill('4');assert '成功' in q.locator('#status').inner_text();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'5 presets invalid/recovery');q.close()
 b.close()
