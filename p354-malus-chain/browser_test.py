from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  pg.locator('#cross').click();assert float(pg.locator('#stats b').first.inner_text())==0
  pg.locator('#three').click();assert abs(float(pg.locator('#stats b').first.inner_text())-.125)<1e-14
  pg.locator('#a1').fill('.1');assert pg.locator('#table tr').count()==0;pg.locator('#a2').fill('90.10000000000001');pg.locator('#solve').click();assert float(pg.locator('#stats b').first.inner_text())>0
  pg.locator('#count').select_option('4');pg.locator('#I').fill('1000000');pg.locator('#solve').click();assert pg.locator('#table tr').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=210})')
  pg.locator('#a1').fill('400');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 cross, three, near-orthogonal, four, invalid and stale clear');b.close()
