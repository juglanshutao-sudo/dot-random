from pathlib import Path
from playwright.sync_api import sync_playwright
import os
def click(q,x,y):q.click('#p'+str(x)+'_'+str(y))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri());assert q.locator('.cell').count()==85
  for x,y in [(-3,0),(3,0),(-2,-1),(2,1),(-1,-2),(1,2),(0,-3),(0,3),(0,-4),(0,4)]:click(q,x,y)
  assert q.locator('.wr').count()==5 and q.locator('.br').count()==5 and '选择己环' in q.locator('#status').inner_text();click(q,-3,0);click(q,-2,0);assert q.locator('#p-3_0.wm').count()==1;q.click('#undo');assert q.locator('#p-3_0.wr').count()==1
  q.select_option('#mode','jump');click(q,-3,0);assert q.locator('#p1_0.dest').count()==1 and q.locator('#p2_0.dest').count()==0;click(q,1,0);assert q.locator('#p-1_0.wm').count()==1 and q.locator('#p0_0.bm').count()==1
  q.select_option('#mode','score');click(q,2,0);click(q,3,0);assert q.locator('#r0').count()==1;q.click('#r0');assert '移除己方' in q.locator('#status').inner_text();click(q,3,0);assert '获胜' in q.locator('#status').inner_text() and '3/3' in q.locator('#score').inner_text()
  q.click('#undo');assert '移除己方' in q.locator('#status').inner_text();q.click('#undo');assert q.locator('#r0').count()==1
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'placement, ordinary/jump, flips, row select and ring third win, undo');q.close()
 b.close()
