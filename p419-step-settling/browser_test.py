from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  pg.locator('#z').fill('0');assert pg.locator('#stats b').count()==0;pg.locator('#solve').click();assert '不安定' in pg.locator('#stats b').nth(2).inner_text()
  pg.locator('#z').fill('1.0000000000000002');pg.locator('#w').fill('.01');pg.locator('#band').fill('.001');pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(2).inner_text())>0
  pg.locator('#z').fill('.01');pg.locator('#solve').click();assert pg.locator('#stats b').count()==3
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('#chart text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=270})')
  pg.locator('#band').fill('0');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#z').fill('.6');pg.locator('#w').fill('1');pg.locator('#band').fill('.09478022484215486');pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(2).inner_text())<3;assert '编号=0' in pg.locator('#detail').inner_text()
  pg.locator('#z').fill('.9');pg.locator('#band').fill('.001523755820519411');pg.locator('#solve').click();assert '编号=1' in pg.locator('#detail').inner_text()
  pg.locator('#z').fill('.9999999999999999');pg.locator('#w').fill('100');pg.locator('#solve').click();assert '下溢' in pg.locator('#stats b').first.inner_text();assert abs(float(pg.locator('#stats b').nth(1).inner_text())/(3.141592653589793/(100*1.414213562373095e-8))-1)<1e-7
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 undamped, near critical, low damping, invalid and stale clear');b.close()
