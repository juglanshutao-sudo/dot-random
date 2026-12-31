from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri());q.click('#c0-1');q.click('#c1-0');assert '玩家 2 获胜' in q.locator('#status').inner_text();q.click('#undo');assert '玩家 2 的回合' in q.locator('#status').inner_text();q.click('#reset');q.click('#c3-4');q.click('#c0-1');q.click('#c1-0');assert '玩家 1 获胜' in q.locator('#status').inner_text();q.select_option('#size','5,6');assert q.locator('.cell').count()==30;q.click('#c3-2');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'both wins undo reset sizes');q.close()
 b.close()
