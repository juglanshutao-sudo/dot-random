from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for mode,txt,n in [('negative','包围圆',5),('line','切线',4),('positive','外切圆',5)]:
   q.locator('#'+mode).click();assert txt in q.locator('#metrics').inner_text();assert q.locator('#plot circle').count()==n;q.locator('#view').select_option('all');assert q.locator('#plot circle').count()==n
  q.locator('#a').fill('0');assert not q.locator('#metrics').inner_text();q.locator('#run').click();assert '请输入' in q.locator('#status').inner_text()
  q.locator('#negative').click();q.locator('#view').select_option('all');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'negative/zero/positive, fit/stale/invalid/no overflow');q.close()
 b.close()
