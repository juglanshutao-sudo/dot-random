import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#data').fill('abba');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '长度 4' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('😀猫😀');pg.locator('#run').click();assert '长度 3' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('');pg.locator('#run').click();assert '长度 0' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('a'*2000);pg.locator('#run').click();assert '长度 2000' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.locator('#data').fill('abacdfgdcaba😀猫😀');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
