from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
levels=json.load(open('levels.json'))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i,l in enumerate(levels):
   q.select_option('#level',str(i))
   for r,c,R,C in l['solution']:q.click('#p'+str(r*4+c));q.click('#p'+str(R*4+C))
   assert q.locator('.covered').count()==16;q.click('#check');assert '完成' in q.locator('#status').inner_text();q.click('#undo');q.click('#check');assert '完成' not in q.locator('#status').inner_text();q.click('#reset');assert q.locator('.covered').count()==0
  q.select_option('#level','2')
  for r,c,R,C in levels[2]['solution']:q.click('#p'+str(r*4+c));q.click('#p'+str(R*4+C))
  q.click('#check');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'four full unique partitions, undo/reset');q.close()
 b.close()
