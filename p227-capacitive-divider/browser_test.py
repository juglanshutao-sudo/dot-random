from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#result tr').count()==4
  pg.locator('#dc').click();assert '相位无定义' in pg.locator('#status').inner_text();assert float(pg.locator('#stats b').nth(1).inner_text())==0
  for id,v in [('C1','.01'),('C2','.01'),('R','.01'),('f','5e-324')]:pg.locator('#'+id).fill(v)
  pg.locator('#solve').click();assert '下溢' in pg.locator('#status').inner_text();assert '90°' in pg.locator('#detail').inner_text()
  pg.locator('#R').fill('0');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0
  pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();assert pg.locator('#curve polyline').count()==1
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 loaded DC, stale clear, invalid, reset');b.close()
