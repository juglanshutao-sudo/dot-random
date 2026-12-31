from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  q.click('#c00');q.click('#p22');assert q.locator('.dest').count()==1;q.locator('.dest').click();assert '蓝' in q.locator('#status').inner_text();q.click('#undo');assert '红' in q.locator('#status').inner_text()
  q.click('#c01');q.click('#p22');assert q.locator('.dest').count()>0;q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True)
  q.locator('.dest').first.click();assert '蓝' in q.locator('#status').inner_text();q.click('#reset');assert q.locator('.cards .card').count()==4
  assert not errs and q.evaluate('document.documentElement.scrollWidth<=innerWidth');print(w,'card selection, rotated turn, undo and shuffle');q.close()
 b.close()
