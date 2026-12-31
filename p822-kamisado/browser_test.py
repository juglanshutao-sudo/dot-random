from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  q.click('#s56');assert q.locator('.dest').count()>0;q.click('#s40');assert '白' in q.locator('#status').inner_text();q.click('#undo');assert '任选' in q.locator('#status').inner_text()
  for i in range(16):
   a=q.locator('.avail').first
   if a.count()==0:break
   a.click();q.locator('.dest').first.click()
  assert q.locator('.tower').count()==16
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);assert not errs and q.evaluate('document.documentElement.scrollWidth<=innerWidth');print(w,'move selection, undo, turn and 16 steps');q.close()
 b.close()
