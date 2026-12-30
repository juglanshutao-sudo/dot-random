from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#result tr').count()==5
  pg.locator('#L2').fill('10');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0
  pg.locator('#perfect').click();assert float(pg.locator('#stats b').nth(1).inner_text())==0
  pg.locator('#M').fill('10.1');pg.locator('#solve').click();assert '超过' in pg.locator('#status').inner_text()
  for id,v in [('L1','.001'),('L2','.081'),('M','.009'),('i1','9'),('i2','-1')]:pg.locator('#'+id).fill(v)
  pg.locator('#solve').click();assert '正半定' in pg.locator('#status').inner_text();assert float(pg.locator('#result tr').nth(2).locator('td').nth(1).inner_text())==0
  pg.locator('#M').fill('.008999999999999');pg.locator('#solve').click();assert '正定' in pg.locator('#status').inner_text();assert float(pg.locator('#result tr').nth(2).locator('td').nth(1).inner_text())>0
  for id,v in [('L1','1000000'),('L2','1000000'),('M','1000000'),('i1','1000'),('i2','-1000')]:pg.locator('#'+id).fill(v)
  pg.locator('#solve').click();assert pg.locator('#result tr').count()==5;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=230})')
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 full coupling, overbound reject, extreme labels, stale clear, reset');b.close()
