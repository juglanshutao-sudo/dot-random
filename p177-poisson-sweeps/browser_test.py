from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});errors=[];req=[];pg.on('pageerror',lambda x:errors.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#result tr').count()==2
  pg.locator('#N').select_option('8');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0;assert pg.locator('#j rect').count()==0
  pg.locator('#reset').click()
  pg.locator('#cap').fill('1');pg.locator('#solve').click();assert '未收敛' in pg.locator('#status').inner_text()
  pg.locator('#cap').fill('');pg.locator('#solve').click();assert pg.locator('#result tr').count()==0
  pg.locator('#reset').click();assert '均达到' in pg.locator('#status').inner_text();assert pg.locator('#trace polyline').count()==2
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not errors,errors;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320, convergence/cap/blank/reset/heatmaps/trace');b.close()
