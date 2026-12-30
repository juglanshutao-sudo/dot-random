from pathlib import Path
from playwright.sync_api import sync_playwright
import os,re
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for x,y in [(11,17),(1,2),(20,20),(0,10)]:
   a.locator('#startA').fill(str(x));a.locator('#startB').fill(str(y));a.locator('#reset').click()
   for k in range(41):
    if a.locator('#move').is_disabled():break
    a.locator('#hint').click();m=re.search(r'取A (\d+)、B (\d+)',a.locator('#status').inner_text());u,v=map(int,m.groups());a.locator('#mode').select_option('both' if u and v else 'A' if u else 'B');a.locator('#count').fill(str(u or v));a.locator('#move').click()
   assert '获胜' in a.locator('#status').inner_text();a.locator('#undo').click();assert not a.locator('#move').is_disabled()
  a.locator('#startA').fill('');a.locator('#reset').click();assert '未改' in a.locator('#status').inner_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS four complete optimal matches, invalid new game, undo')
 b.close()
