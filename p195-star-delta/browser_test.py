from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#result tr').count()==3;assert pg.locator('#currents tr').count()==3
  pg.locator('#mode').select_option('D');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0
  pg.locator('#solve').click();assert pg.locator('#result tr').count()==3
  for id,v in [('r1','.01'),('r2','.01'),('r3','1000000'),('v1','100'),('v2','100'),('v3','100')]:pg.locator('#'+id).fill(v)
  pg.locator('#solve').click();assert all(float(pg.locator('#currents tr').nth(i).locator('td').nth(1).inner_text())==0 for i in range(3))
  pg.locator('#v3').fill('99');pg.locator('#solve').click();assert all(float(pg.locator('#currents tr').nth(i).locator('td').nth(3).inner_text())<1e-10 for i in range(3))
  pg.locator('#r1').fill('0');pg.locator('#solve').click();assert pg.locator('#result tr').count()==0
  pg.locator('#reset').click();assert pg.locator('#diagram rect').count()==6
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 topology, terminal currents, stale clear, invalid, reset');b.close()
