from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri());q.click('#reset')
  for i in [6,8,16,18]:q.click('#p'+str(i))
  q.click('#p6');q.click('#p7');assert '建造' in q.locator('#status').inner_text();q.click('#p6');assert '橙' in q.locator('#status').inner_text();q.click('#undo');assert '建造' in q.locator('#status').inner_text();q.click('#p6');q.click('#p16');q.locator('.dest').first.click();assert '建造' in q.locator('#status').inner_text()
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);assert not errs and q.evaluate('document.documentElement.scrollWidth<=innerWidth');print(w,'free setup, movement, build and undo');q.close()
 b.close()
