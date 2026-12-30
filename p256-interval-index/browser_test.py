import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '命中 4 项' in pg.locator('#result').inner_text()
  pg.locator('#mode').select_option('half');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '命中 2 项' in pg.locator('#result').inner_text()
  pg.locator('#r').fill('3');pg.locator('#run').click();assert '半开左<右' in pg.locator('#err').inner_text()
  pg.locator('#mode').select_option('closed');pg.locator('#run').click();assert '命中 3 项' in pg.locator('#result').inner_text()
  pg.locator('#r').fill('5');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
