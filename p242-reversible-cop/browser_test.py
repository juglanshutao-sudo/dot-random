from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert float(pg.locator('#stats b').first.inner_text())==9
  pg.locator('#narrow').click();assert float(pg.locator('#stats b').first.inner_text())==300
  pg.locator('#Th').fill('300');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0
  pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#Th').fill('300.000001');pg.locator('#W').fill('1000000');pg.locator('#solve').click();assert float(pg.locator('#stats b').first.inner_text())==3e8
  assert float(pg.locator('#stats b').nth(2).inner_text())==1e-6
  pg.locator('#Th').fill('300.0000009999999');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#Tc').fill('1');pg.locator('#Th').fill('1.000001');pg.locator('#solve').click();assert float(pg.locator('#stats b').first.inner_text())==1e6
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#reset').click();assert pg.locator('#curve polyline').count()==2
  pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 COP, equal blocked, narrow extremes, stale clear, reset');b.close()
