from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
levels=json.loads(Path('levels.json').read_text());dirs=[-4,1,4,-1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for k,l in enumerate(levels):
   q.locator('#level').select_option(str(k));q.locator('#reset').click()
   for i,ray in enumerate(l['solution']):
    q.locator(f'#c{l["clues"][i]}').click()
    for d,n in enumerate(ray):
     if n:q.locator(f'#c{l["clues"][i]+dirs[d]*n}').click()
   q.locator('#check').click();assert '恭喜' in q.locator('#status').inner_text();q.locator('#undo').click();q.locator('#check').click();assert '未满足' in q.locator('#status').inner_text();q.locator('#hint').click();assert '恭喜' in q.locator('#status').inner_text()
  q.locator('#level').select_option('0');q.locator('#reset').click();q.locator('#hint').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'4 manual wins/arrow endpoints/undo/hint/no overflow');q.close()
 b.close()
