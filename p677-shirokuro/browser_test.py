from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
levels=json.load(open('levels.json'))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i,l in enumerate(levels):
   q.select_option('#level',str(i))
   for a,z in zip(l['b'],l['solution']):q.click('#p'+str(a));q.click('#p'+str(z))
   assert '完成' in q.locator('#status').inner_text();q.click('#undo');assert '4/5' in q.locator('#status').inner_text();q.click('#reset');assert '0/5' in q.locator('#status').inner_text()
  q.select_option('#level','1');q.click('#p'+str(levels[1]['b'][0]));q.click('#p'+str(levels[1]['solution'][0]));assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'all 4 levels solved, undo/reset');q.close()
 b.close()
