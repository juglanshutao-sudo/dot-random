from pathlib import Path
from playwright.sync_api import sync_playwright
import os
def click(q,x,y):q.click('#p'+str(x)+'_'+str(y))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri());assert q.locator('.black').count()==14 and q.locator('.white').count()==14
  click(q,1,-2);assert q.locator('#d5').is_enabled();q.click('#d5');assert '白方' in q.locator('#status').inner_text();q.click('#undo');assert '黑方' in q.locator('#status').inner_text()
  q.select_option('#mode','train');assert q.locator('.black').count()==14 and q.locator('.white').count()==9
  click(q,2,0);assert q.locator('#d0').is_disabled();click(q,1,0);assert q.locator('#d0').is_disabled();click(q,0,0);assert q.locator('#d0').is_enabled();q.click('#d0');assert '获胜' in q.locator('#status').inner_text() and q.locator('.white').count()==8 and '6/6' in q.locator('#score').inner_text()
  q.click('#undo');assert q.locator('.white').count()==9;click(q,0,0);click(q,1,0);click(q,2,0)
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'standard move, 3v2 vs illegal equal force, sixth ejection, undo');q.close()
 b.close()
