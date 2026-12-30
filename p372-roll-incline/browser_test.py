from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  pg.locator('#deg').fill('45');assert pg.locator('#table tr').count()==0;pg.locator('#mu').fill('.5');pg.locator('#solve').click();assert '均满足' in pg.locator('#status').inner_text()
  pg.locator('#mu').fill('.49999999999999994');pg.locator('#solve').click();assert '不满足' in pg.locator('#table tr').last.inner_text()
  pg.locator('#deg').fill('89');pg.locator('#m').fill('1000');pg.locator('#s').fill('100');pg.locator('#solve').click();assert pg.locator('#table tr').count()==3
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for id in ['diagram','energy']:assert pg.locator('#'+id+' text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=x.ownerSVGElement.viewBox.baseVal.height})')
  pg.locator('#deg').fill('90');pg.locator('#solve').click();assert pg.locator('#table tr').count()==0
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 45 boundary, near vertical, invalid and stale clear');b.close()
