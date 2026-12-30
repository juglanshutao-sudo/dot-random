from pathlib import Path
from playwright.sync_api import sync_playwright
import os
r=(Path(__file__).resolve().parents[4]/'p276-cutout-mass/index.html')
ids=['W','H','density','R','X','Y','w','h','x','y']
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];requests=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:requests.append(x.url));pg.goto(r.as_uri())
  assert pg.locator('#result tr').count()==4
  for v in [[10000,.22,.001,.1,.11,.11,.1,.1,9999.94,.11],[.22,10000,10000,.1,.11,.11,.1,.1,.11,9999.94],[10000,10000,10000,.1,.11,.11,9999.5,9999.98,5000.24,5000],[1,1,.001,.1,.11,.11,.1,.1,.325,.11]]:
   for k,x in zip(ids,v):pg.locator('#'+k).fill(str(x))
   assert pg.locator('#result tr').count()==0 and '待重算' in pg.locator('#status').inner_text()
   pg.locator('#solve').click()
   assert pg.locator('#result tr').count()==4,pg.locator('#status').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert pg.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=330})')
  pg.locator('#invalid').click();assert '重叠' in pg.locator('#status').inner_text();assert pg.locator('#result tr').count()==0
  pg.locator('#reset').click();pg.locator('#density').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#status').inner_text();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.screenshot(path=f'P276-{w}.png',full_page=True)
  assert not err and all(x.startswith('file:') for x in requests);pg.close();print(w,'offline actual interaction PASS')
 b.close()
