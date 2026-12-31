from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
fix=json.load(open('fixtures.json'))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri());assert q.locator('.cell').count()==42
  for _ in range(6):q.click('#c0')
  assert q.locator('#c0').is_disabled();q.click('#undo');assert q.locator('#c0').is_enabled()
  for key,seq in fix.items():
   q.click('#reset')
   for c in seq:q.click('#c'+str(c))
   assert ('和棋' if key=='draw' else '获胜') in q.locator('#status').inner_text()
   assert q.locator('#columns button:disabled').count()==7
   if key!='draw':assert q.locator('.win').count()>=4
  q.click('#reset')
  for c in fix['win8']:q.click('#c'+str(c))
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'full column, undo, 4 directions and full draw');q.close()
 b.close()
