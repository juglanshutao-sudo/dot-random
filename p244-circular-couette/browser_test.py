from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#result tr').count()==3
  pg.locator('#solid').click();assert float(pg.locator('#stats b').first.inner_text())==0
  pg.locator('#Ro').fill('20');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0
  pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  for id,v in [('Ri','499.9'),('Ro','500'),('L','10'),('mu','100'),('rpmi','10000'),('rpmo','-10000')]:pg.locator('#'+id).fill(v)
  pg.locator('#solve').click();assert pg.locator('#result tr').count()==3
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for svg in ['diagram','velocity','shear']:assert pg.locator('#'+svg+' text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=x.ownerSVGElement.viewBox.baseVal.height})')
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 solid rotation, thin gap/extreme bounds, SVG labels, stale clear, reset');b.close()
