from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for mode in [0,1,2]:
   a.locator('#level').select_option(index=mode)
   for k in range(16):
    if '获胜' in a.locator('#status').inner_text():break
    if mode==1 and not a.locator('#ai').is_disabled():a.locator('#ai').click()
    elif mode<2:
     a.locator('#hint').click();a.locator('#board .hint').click();a.locator('#board .hint').click()
    else:a.locator('#board .legal').first.click();a.locator('#board .legal').first.click()
   assert '获胜' in a.locator('#status').inner_text();a.locator('#undo').click();assert '获胜' not in a.locator('#status').inner_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS three complete Isolation rounds')
 b.close()
