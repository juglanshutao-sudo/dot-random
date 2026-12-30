import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '0.60000, 0.40000' in pg.locator('#result').inner_text()
  pg.locator('#type').select_option('periodic');assert pg.locator('#result').inner_text()=='';pg.locator('#steps').fill('9');pg.locator('#run').click();assert '当前TV 0.50000，平均TV 0.00000' in pg.locator('#result').inner_text()
  pg.locator('#type').select_option('reducible');pg.locator('#run').click();assert '0.00000, 0.40000, 0.60000' in pg.locator('#result').inner_text()
  pg.locator('#start').fill('1,1,1');pg.locator('#run').click();assert '和为1' in pg.locator('#err').inner_text()
  pg.locator('#type').select_option('periodic');pg.locator('#steps').fill('29');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
