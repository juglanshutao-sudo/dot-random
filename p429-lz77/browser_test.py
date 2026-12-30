import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '回环通过' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('0');assert pg.locator('#result').inner_text()=='';pg.locator('#go').click();assert 'Greedy 4 B' in pg.locator('#result').inner_text()
  pg.locator('#w').fill('0');pg.locator('#go').click();assert '窗口' in pg.locator('#err').inner_text()
  pg.locator('#w').fill('255');pg.locator('#n').fill('2048');pg.locator('#mode').select_option('uniform');pg.locator('#go').click();assert '回环通过' in pg.locator('#result').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('256');pg.locator('#w').fill('32');pg.locator('#mode').select_option('motif');pg.locator('#go').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
