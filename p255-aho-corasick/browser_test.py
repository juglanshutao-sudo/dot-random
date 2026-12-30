import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#text').fill('aaa');pg.locator('#patterns').fill('a\naa\naa');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '命中 7 次' in pg.locator('#result').inner_text()
  pg.locator('#text').fill('😀猫😀');pg.locator('#patterns').fill('😀\n猫😀');pg.locator('#run').click();assert '命中 3 次' in pg.locator('#result').inner_text()
  pg.locator('#patterns').fill('');pg.locator('#run').click();assert '非空模式' in pg.locator('#err').inner_text()
  pg.locator('#text').fill('ushers she hers 猫😀猫');pg.locator('#patterns').fill('he\nshe\nhers\n猫\n😀猫');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
