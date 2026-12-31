from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i in [0,24,1,23,5,22,6]:q.click('#p'+str(i))
  assert '黑方获胜' in q.locator('#status').inner_text() and q.locator('.win').count()==4
  q.click('#undo');assert '获胜' not in q.locator('#status').inner_text();q.click('#reset')
  for i in [0,24,2,22,10,14,12,18]:q.click('#p'+str(i))
  q.click('#p0');assert q.locator('.available').count()>0;q.click('#p4');assert q.locator('#p0.ink').count()==1;q.click('#p1');assert q.locator('#p1.ink').count()==1;q.click('#undo');assert q.locator('#p0.ink').count()==1
  q.click('#p0');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'win, undo, phase switch, legal/illegal moves');q.close()
 b.close()
