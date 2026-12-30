from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  pg.locator('#B').fill('6');assert pg.locator('#table tr').count()==0;pg.locator('#H').fill('10');pg.locator('#T').fill('2');pg.locator('#KG').fill('2.5');pg.locator('#solve').click();assert '中性' in pg.locator('#status').inner_text()
  pg.locator('#KG').fill('2.5000000000000004');pg.locator('#solve').click();assert '不稳定' in pg.locator('#status').inner_text()
  pg.locator('#B').fill('100');pg.locator('#T').fill('.01');pg.locator('#solve').click();assert pg.locator('#stats b').count()==3
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=270})')
  pg.locator('#T').fill('10');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 exact neutral, adjacent, large BM, invalid and stale clear');b.close()
