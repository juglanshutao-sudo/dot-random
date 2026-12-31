from pathlib import Path
from playwright.sync_api import sync_playwright
import os
def click(q,p):q.click('#p'+str(p[0])+'_'+str(p[1]))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  assert q.locator('.cell').count()==61
  click(q,(0,0));q.click('#swap');assert '白棋：玩家 2' in q.locator('#owners').inner_text();assert '玩家 1（黑）' in q.locator('#status').inner_text();q.click('#undo');assert '白棋：玩家 1' in q.locator('#owners').inner_text();q.click('#reset')
  for pt in [(0,0),(0,-4),(1,0),(2,-4),(2,0)]:click(q,pt)
  assert '玩家 2（黑）获胜' in q.locator('#status').inner_text() and q.locator('.endline').count()==3
  q.click('#undo');assert '获胜' not in q.locator('#status').inner_text();q.click('#reset')
  for pt in [(-2,0),(0,-4),(-1,0),(2,-4),(1,0),(4,-4),(0,0)]:click(q,pt)
  assert '玩家 1（白）获胜' in q.locator('#status').inner_text() and q.locator('.endline').count()==4
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'61 cells, swap/undo, three loss, four win');q.close()
 b.close()
