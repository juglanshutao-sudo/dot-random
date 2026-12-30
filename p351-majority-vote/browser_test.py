import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '严格多数 1' in pg.locator('#result').inner_text()
  pg.locator('#no').click();assert '严格多数 无' in pg.locator('#result').inner_text()
  pg.locator('#tie').click();assert '认证 2 / 4；严格多数 无' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('0,1,0');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '严格多数 0' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('');pg.locator('#run').click();assert '候选 无' in pg.locator('#result').inner_text()
  pg.locator('#yes').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
