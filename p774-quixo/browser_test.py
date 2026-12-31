from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
fix=json.load(open('fixtures.json'))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri());assert q.locator('.cell').count()==25
  q.click('#p12');assert q.locator('.selected').count()==0;q.click('#p0');assert q.locator('.dest').count()==2;q.click('#undo');assert q.locator('.selected').count()==0;q.click('#p2');assert q.locator('.dest').count()==3;q.click('#p0');assert q.locator('#p0.cross').count()==1;q.click('#undo');assert q.locator('.cross').count()==0
  for key,seq in fix.items():
   q.click('#reset')
   for i,j in seq:q.click('#p'+str(i));q.click('#p'+str(j))
   assert '方胜' in q.locator('#status').inner_text() and q.locator('.win').count()==5
   assert ('对手成线' if key in ['enemy','both'] else '己方五连') in q.locator('#status').inner_text()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'corner/edge options, undo, own/enemy/both outcome');q.close()
 b.close()
