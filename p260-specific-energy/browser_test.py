from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#result tr').count()==2
  pg.locator('#critical').click();assert pg.locator('#result tr').count()==1
  pg.locator('#none').click();assert '无正' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0
  pg.locator('#E').fill('10000');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#stats b').count()==0
  pg.locator('#b').fill('100');pg.locator('#Q').fill('.001');pg.locator('#solve').click();assert pg.locator('#result tr').count()==2;assert '超出固定图域' in pg.locator('#detail').inner_text()
  for btn in ['critical','none']:
   pg.locator('#'+btn).click();assert '当前允许E范围内无法演示' in pg.locator('#status').inner_text();assert pg.locator('#E').input_value()=='10000';assert pg.locator('#result tr').count()==2
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');assert pg.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=310})')
  pg.locator('#Q').fill('0');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 double roots, critical/no root, extreme graph labels, stale clear, reset');b.close()
