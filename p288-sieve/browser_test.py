import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '素数 25 个' in pg.locator('#result').inner_text();assert '2 × 2 × 3 × 7' in pg.locator('#factor').inner_text()
  pg.locator('#n').fill('1');pg.locator('#x').fill('1');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '素数 0 个' in pg.locator('#result').inner_text()
  pg.locator('#x').fill('2');pg.locator('#run').click();assert '筛上限' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('100000');pg.locator('#x').fill('99991');pg.locator('#run').click();assert '9592' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.locator('#n').fill('100');pg.locator('#x').fill('84');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
