import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert 'RMQ索引 4' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('4,4,4');assert pg.locator('#result').inner_text()=='';pg.locator('#l').fill('0');pg.locator('#r').fill('2');pg.locator('#go').click();assert 'RMQ索引 0' in pg.locator('#result').inner_text()
  pg.locator('#r').fill('3');pg.locator('#go').click();assert '闭区间' in pg.locator('#err').inner_text()
  pg.locator('#data').fill(','.join(['9007199254740991']*100));pg.locator('#r').fill('99');pg.locator('#go').click();assert 'RMQ索引 0' in pg.locator('#result').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#data').fill('5,3,3,8,2,7,2');pg.locator('#l').fill('1');pg.locator('#r').fill('6');pg.locator('#go').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
