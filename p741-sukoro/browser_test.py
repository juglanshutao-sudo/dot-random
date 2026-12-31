from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
levels=json.load(open('levels.json'))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i,l in enumerate(levels):
   q.select_option('#level',str(i));cl=dict(l['clues']);n=next(iter(cl));q.click('#p'+str(n));assert q.locator('#p'+str(n)).inner_text()==str(cl[n])
   for j,v in enumerate(l['solution']):
    if j not in cl:
     for _ in range(v):q.click('#p'+str(j))
   q.click('#check');assert '完成' in q.locator('#status').inner_text();q.click('#undo');q.click('#check');assert '完成' not in q.locator('#status').inner_text();q.click('#reset');assert q.locator('.fill').count()==0
  l=levels[2];q.select_option('#level','2');cl=dict(l['clues'])
  for j,v in enumerate(l['solution']):
   if j not in cl:
    for _ in range(v):q.click('#p'+str(j))
  q.click('#check');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'four full solutions, clue immutability, undo, reset');q.close()
 b.close()
