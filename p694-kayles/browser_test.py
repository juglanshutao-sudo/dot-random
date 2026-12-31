from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri());q.select_option('#n','7');q.check('#study');q.select_option('#len','1')
  for i in range(7):q.click('#p'+str(i))
  assert '玩家 1 获胜' in q.locator('#status').inner_text();q.click('#undo');assert '玩家 1 的回合' in q.locator('#status').inner_text();q.click('#reset');q.select_option('#len','2');q.click('#p1');assert q.locator('#p0').is_disabled();q.select_option('#len','1')
  for i in [0,3,4,5,6]:q.click('#p'+str(i))
  assert '玩家 2 获胜' in q.locator('#status').inner_text();q.select_option('#n','12');q.select_option('#len','2');q.click('#p4');assert '4 + 6' in q.locator('#analysis').inner_text();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'both wins, split, undo, gap legality');q.close()
 b.close()
