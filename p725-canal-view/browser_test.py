from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
levels=json.load(open('levels.json'))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i,l in enumerate(levels):
   q.select_option('#level',str(i))
   q.click('#p'+str(l['clues'][0][0]));assert q.locator('.ray').count()>=1
   for j in l['solution']:q.click('#p'+str(j))
   q.click('#check');assert '完成' in q.locator('#status').inner_text();q.click('#undo');q.click('#check');assert '完成' not in q.locator('#status').inner_text();q.click('#reset');assert q.locator('.black').count()==0
  q.select_option('#level','2')
  for j in levels[2]['solution']:q.click('#p'+str(j))
  q.click('#check');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'four solves, undo, reset');q.close()
 b.close()
