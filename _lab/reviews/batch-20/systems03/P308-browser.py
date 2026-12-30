from pathlib import Path
from playwright.sync_api import sync_playwright
import os
r=(Path(__file__).resolve().parents[4]/'p308-involute-geometry/index.html')
ids=['rp','alpha','t','end']
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':850},offline=True);err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda e:req.append(e.url));pg.goto(r.as_uri())
  for v in [[.1,0,0,.05],[10000,45,3,3],[.1,45,.05,.05],[10000,0,3,3]]:
   for k,x in zip(ids,v):pg.locator('#'+k).fill(str(x))
   assert '待重算' in pg.locator('#status').inner_text() and pg.locator('#stats b').count()==0
   pg.locator('#solve').click();assert pg.locator('#stats b').count()==3,pg.locator('#status').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert pg.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=380})')
  pg.locator('#reset').click();pg.locator('#pitch').click();assert abs(float(pg.locator('#stats b').nth(1).inner_text())-100)<1e-6
  pg.locator('#t').fill('0');pg.locator('#end').fill('.05');pg.locator('#solve').click();pg.locator('#pitch').click();assert '超出当前' in pg.locator('#status').inner_text() and float(pg.locator('#t').input_value())==0
  pg.locator('#alpha').fill('46');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.locator('#rp').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#status').inner_text()
  pg.locator('#reset').click();pg.screenshot(path=f'P308-{w}.png',full_page=True);assert not err and all(x.startswith('file:') for x in req);pg.close();print(w,'offline PASS')
 b.close()
