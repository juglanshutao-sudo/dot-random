from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert '全宽无拉' in pg.locator('#status').inner_text()
  pg.locator('#B').fill('.6');pg.locator('#e').fill('.1');pg.locator('#solve').click();assert '全宽无拉' in pg.locator('#status').inner_text();assert float(pg.locator('#stats b').first.inner_text())==0
  pg.locator('#e').fill('.1000000001');pg.locator('#solve').click();assert '部分接触' in pg.locator('#status').inner_text();pg.locator('#reset').click()
  pg.locator('#partial').click();assert '部分接触' in pg.locator('#status').inner_text()
  pg.locator('#e').fill('1.5');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0
  pg.locator('#solve').click();assert '无有限' in pg.locator('#status').inner_text();assert pg.locator('#diagram polygon').count()==0
  pg.locator('#P').fill('0');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();assert pg.locator('#diagram polygon').count()==1
  for e in ['-20','20','-19.123456789','19.123456789']:
   pg.locator('#B').fill('.1');pg.locator('#e').fill(e);pg.locator('#solve').click()
   assert pg.locator('#diagram text').first.evaluate('(x)=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700}',timeout=5000)
  pg.locator('#reset').click()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 full, partial, edge, stale clear, invalid, reset');b.close()
