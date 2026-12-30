from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert float(pg.locator('#stats b').first.inner_text())==1500
  pg.locator('#sync').click();assert float(pg.locator('#stats b').nth(2).inner_text())==0
  pg.locator('#start').click();assert float(pg.locator('#stats b').nth(1).inner_text())==0
  pg.locator('#s').fill('-.5');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#stats b').count()==0
  pg.locator('#f').fill('400');pg.locator('#poles').fill('2');pg.locator('#sb').fill('2');pg.locator('#solve').click();assert '发电' in pg.locator('#status').inner_text();assert '超出' in pg.locator('#detail').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for id in ['diagram','curve']:assert pg.locator('#'+id+' text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=x.ownerSVGElement.viewBox.baseVal.height})')
  pg.locator('#poles').fill('3');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 sync, start, generating, peak out of range, stale clear, SVG labels, reset');b.close()
