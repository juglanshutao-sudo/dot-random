from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#result tr').count()==2;assert pg.locator('#curves circle').count()==42
  pg.locator('#func').select_option('exp');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0
  pg.locator('#solve').click();assert float(pg.locator('#result tr').first.locator('td').nth(1).inner_text())<1e-10
  pg.locator('#n').fill('33');pg.locator('#solve').click();assert pg.locator('#result tr').count()==0
  pg.locator('#reset').click();assert pg.locator('#errors polyline').count()==2
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 curves, nodes, alternate function, invalidation, bounds');b.close()
