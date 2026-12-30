from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#result tr').count()==5
  pg.locator('#pitch').click();assert abs(float(pg.locator('#stats b').nth(1).inner_text())-100)<1e-7
  pg.locator('#t').fill('.05');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0
  pg.locator('#end').fill('.05');pg.locator('#solve').click();pg.locator('#pitch').click();assert '超出当前' in pg.locator('#status').inner_text()
  for id,v in [('rp','10000'),('alpha','45'),('end','3'),('t','3')]:pg.locator('#'+id).fill(v)
  pg.locator('#solve').click();assert pg.locator('#stats b').count()==3;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=380})')
  pg.locator('#t').fill('3.1');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 reference pitch, out-of-range button, extrema/labels, stale clear, reset');b.close()
