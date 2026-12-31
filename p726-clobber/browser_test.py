from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for size,n in [('4x4',16),('5x6',30)]:
   q.select_option('#size',size);assert q.locator('.cell').count()==n
   q.click('#p0');assert q.locator('.available').count()==2;q.click('#p5' if size=='4x4' else '#p7');assert q.locator('#p0.ink').count()==1;q.click('#p0');q.click('#p1');assert q.locator('#p0.empty').count()==1;q.click('#undo');assert q.locator('#p0.ink').count()==1
   steps=0
   while '获胜' not in q.locator('#status').inner_text():
    move=q.evaluate('moves(s)[0]');assert move
    q.click('#p'+str(move[0]));q.click('#p'+str(move[1]));steps+=1;assert steps<n
   q.click('#undo');assert '获胜' not in q.locator('#status').inner_text()
  q.click('#reset');q.click('#p0');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'both board sizes complete to terminal, undo, reset, invalid diagonal');q.close()
 b.close()
