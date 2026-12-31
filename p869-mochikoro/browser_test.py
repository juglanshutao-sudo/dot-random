from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i,l in enumerate(json.load(open('levels.json'))):
   q.select_option('#level',str(i))
   for j,c in enumerate(l['solution']):
    if str(j) in l['clues']:continue
    q.click('#p'+str(j))
    if c==0:q.click('#p'+str(j))
   q.click('#check');assert '完成：' in q.locator('#status').inner_text()
   if i==3:q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True)
   q.click('#undo');q.click('#check');assert '尚未' in q.locator('#status').inner_text()
  assert not errs and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  print(w,'4 unique solutions entered, undo');q.close()
 b.close()
