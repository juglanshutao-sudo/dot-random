import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '解数 2' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('1');assert pg.locator('#result').inner_text()=='';pg.locator('#rows').fill('10\n11');pg.locator('#go').click();assert '无解' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('0');pg.locator('#rows').fill('');pg.locator('#go').click();assert '解数 1' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('40');pg.locator('#rows').fill('');pg.locator('#go').click();assert '1099511627776' in pg.locator('#result').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('3');pg.locator('#rows').fill('1101\n0110');pg.locator('#go').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
