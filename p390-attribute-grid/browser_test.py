from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for path in [[0,1,2,3],[0,4,8,12],[0,5,10,15]]:
   a.locator('#reset').click()
   for i,k in enumerate(path):
    a.locator(f'#pool [data-v="{i}"]').click();a.locator('#pool [data-v="14"]').click();a.locator(f'#board [data-i="{k}"]').click()
   assert '获胜' in a.locator('#status').inner_text() and a.locator('#board .win').count()==4
   a.locator('#undo').click();assert '放置' in a.locator('#status').inner_text();a.locator('#undo').click();assert '选一枚' in a.locator('#status').inner_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS horizontal vertical diagonal wins and undo')
 b.close()
