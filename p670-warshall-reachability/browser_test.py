import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '可达对 12' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('3');pg.locator('#a').fill('0 1\n1 2');assert '输入已变更' in pg.locator('#result').inner_text();assert not pg.locator('#table').inner_text();pg.locator('#go').click();assert '可达对 3' in pg.locator('#result').inner_text()
  pg.locator('#mode').check();pg.locator('#go').click();assert '可达对 6' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('64');pg.locator('#a').fill('0 63');pg.locator('#go').click();assert '可达对 65' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('0 64');pg.locator('#go').click();assert '越界' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('5');pg.locator('#mode').uncheck();pg.locator('#a').fill('0 1\n1 2\n2 0\n2 3');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
