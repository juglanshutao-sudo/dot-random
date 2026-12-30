from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  pg.locator('#q').fill('0');assert pg.locator('#table tr').count()==0;pg.locator('#solve').click();assert float(pg.locator('#stats b').first.inner_text())==1
  pg.locator('#q').fill('8');pg.locator('#N').fill('8');pg.locator('#solve').click();assert 'Nyquist' in pg.locator('#status').inner_text();assert float(pg.locator('#table tr').nth(1).locator('td').nth(3).inner_text())>0.999
  pg.locator('#ratio').fill('200');pg.locator('#q').fill('-40');pg.locator('#N').fill('4096');pg.locator('#solve').click();assert pg.locator('#stats b').count()==3
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('#chart text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=270})')
  pg.locator('#N').fill('0');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 central, alias, maximum N/angle, invalid and stale clear');b.close()
