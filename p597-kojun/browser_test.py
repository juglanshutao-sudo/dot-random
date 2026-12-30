from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
levels=json.loads(Path('levels.json').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for k,l in enumerate(levels):
   q.locator('#level').select_option(str(k));q.locator('#reset').click()
   for i,v in enumerate(l['solution']):
    if not l['c'][i]:q.locator(f'#c{i}').click();q.locator(f'#d{v}').click()
   q.locator('#check').click();assert '恭喜' in q.locator('#status').inner_text();q.locator('#undo').click();q.locator('#check').click();assert '尚未' in q.locator('#status').inner_text();q.locator('#hint').click();assert '恭喜' in q.locator('#status').inner_text()
  q.locator('#level').select_option('0');q.locator('#reset').click();q.locator('#hint').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'4 manual wins/number input/undo/hint/no overflow');q.close()
 b.close()
