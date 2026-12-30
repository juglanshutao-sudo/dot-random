import math,os
from pathlib import Path
from playwright.sync_api import sync_playwright
r=(Path(__file__).resolve().parents[4]/'p180-contact-ladder')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];requests=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda e:requests.append(e.url));pg.goto((r/'index.html').as_uri())
  assert '满足' in pg.locator('#status').inner_text()
  pg.locator('#mu').fill('0');assert pg.locator('#result tr').count()==0 and '待重算' in pg.locator('#status').inner_text()
  pg.locator('#solve').click();assert '不足' in pg.locator('#status').inner_text()
  for id,v in [('deg','45'),('W','100'),('P','100'),('q','1'),('mu','.75')]:pg.locator('#'+id).fill(v)
  pg.locator('#solve').click();assert '满足' in pg.locator('#status').inner_text()
  vals=[float(x) for x in pg.locator('#stats b').all_inner_texts()];assert vals==[200,150,150],vals
  pg.locator('#mu').fill('.7499');pg.locator('#solve').click();assert '不足' in pg.locator('#status').inner_text()
  pg.locator('#q').fill('0');pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(2).inner_text())==50
  pg.locator('#deg').fill('');pg.locator('#solve').click();assert pg.locator('#result tr').count()==0 and '必填' in pg.locator('#status').inner_text()
  pg.locator('#reset').click();assert pg.locator('#diagram path[marker-end]').count()==5
  pg.locator('#P').fill('0');pg.locator('#solve').click();assert pg.locator('#diagram path[marker-end]').count()==4
  pg.locator('#reset').click();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith(('file:','data:','blob:')) for x in requests)
  pg.screenshot(path=f'P180-{w}.png',full_page=True);print(w,'PASS');pg.close()
 b.close()
