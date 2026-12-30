from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#table tr').count()==8
  pg.locator('#n1').fill('2');assert pg.locator('#table tr').count()==0;pg.locator('#n2').fill('1');pg.locator('#u').fill('.5');pg.locator('#solve').click();assert '临界' in pg.locator('#status').inner_text()
  pg.locator('#u').fill('.5000000000000001');pg.locator('#solve').click();assert '全反射' in pg.locator('#status').inner_text()
  pg.locator('#n1').fill('1.5');pg.locator('#n2').fill('1.5000000000000002');pg.locator('#R').fill('100');pg.locator('#solve').click();assert pg.locator('#stats b').count()==3
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=280})')
  pg.locator('#R').fill('0');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 critical/TIR adjacent, tiny index contrast, invalid and stale clear');b.close()
