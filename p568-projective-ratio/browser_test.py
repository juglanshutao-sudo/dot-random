from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  q.locator('#pole').click();assert '极点' in q.locator('#status').inner_text();assert '屏蔽' in q.locator('#metrics').inner_text()
  q.locator('#b').fill('0');assert not q.locator('#metrics').inner_text();q.locator('#run').click();assert '无效' in q.locator('#status').inner_text()
  q.locator('#reset').click();assert '已计算' in q.locator('#status').inner_text();q.locator('#A').fill('0');q.locator('#run').click();assert '无效' in q.locator('#status').inner_text()
  q.locator('#reset').click();q.locator('#c').fill('-1');q.locator('#run').click();assert '极点' in q.locator('#status').inner_text();q.locator('#reset').click()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'finite/pole/singular/duplicate/stale/no overflow');q.close()
 b.close()
