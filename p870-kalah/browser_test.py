from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri());q.click('#p2');assert q.locator('#p6').inner_text()=='1' and '再走' in q.locator('#status').inner_text();q.click('#undo');assert q.locator('#p6').inner_text()=='0';q.click('#p2');q.click('#p4');assert '赤' in q.locator('#status').inner_text();q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs;print(w,'sowing, extra turn, undo, opponent turn');q.close()
 b.close()
