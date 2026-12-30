from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#result tr').count()==4
  pg.locator('#mode').select_option('tensor');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0
  pg.locator('#solve').click();pg.locator('#principal').click();assert abs(float(pg.locator('#result tr').nth(2).locator('td').nth(2).inner_text()))<1e-10
  pg.locator('#Ix').fill('20');pg.locator('#Ixy').fill('0');pg.locator('#solve').click();assert '任意轴' in pg.locator('#status').inner_text()
  pg.locator('#Ixy').fill('20');pg.locator('#solve').click();assert pg.locator('#result tr').count()==0
  pg.locator('#reset').click();pg.locator('#w').fill('10000');pg.locator('#h').fill('.1');pg.locator('#solve').click();assert pg.locator('#result tr').count()==4;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for id in ['diagram','plot']:assert pg.locator('#'+id+' text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=x.ownerSVGElement.viewBox.baseVal.height})')
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 principal, isotropic, invalid, extreme geometry/labels, stale clear, reset');b.close()
