from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert '标准' in pg.locator('#status').inner_text()
  pg.locator('#slider').fill('360');assert float(pg.locator('#stats b').nth(2).inner_text())==0
  pg.locator('#prolate').click();assert '长幅' in pg.locator('#status').inner_text();assert float(pg.locator('#stats b').nth(1).inner_text())<0
  pg.locator('#R').fill('10');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#slider').is_disabled()
  pg.locator('#ratio').fill('3');pg.locator('#omega').fill('100');pg.locator('#deg').fill('720');pg.locator('#solve').click();assert pg.locator('#stats b').count()==3;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=315})')
  pg.locator('#ratio').fill('4');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 cusp, prolate, slider, extremes, labels, stale clear, invalid, reset');b.close()
