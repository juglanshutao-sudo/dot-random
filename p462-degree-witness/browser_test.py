import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '可以图化' in pg.locator('#result').inner_text()
  pg.locator('#bad').click();assert '不能图化' in pg.locator('#result').inner_text();assert pg.locator('#graph svg').count()==0
  pg.locator('#degrees').fill('0');assert '输入已变更' in pg.locator('#result').inner_text();pg.locator('#go').click();assert '0 条边' in pg.locator('#result').inner_text()
  pg.locator('#degrees').fill('1,-1');pg.locator('#go').click();assert '非负整数' in pg.locator('#err').inner_text()
  pg.locator('#degrees').fill(','.join(['23']*24));pg.locator('#go').click();assert '276 条边' in pg.locator('#result').inner_text();assert pg.locator('#graph svg circle').count()==24;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#degrees').fill('3,3,2,2,2,2');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
