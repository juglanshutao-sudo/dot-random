import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#grid .cell').count()==6
  pg.locator('#n').fill('0');assert pg.locator('#result').inner_text()=='';pg.locator('#s').fill('0');pg.locator('#run').click();assert 'Bellman残差 1.00000' in pg.locator('#result').inner_text()
  pg.locator('#g').fill('1');pg.locator('#run').click();assert '折扣' in pg.locator('#err').inner_text()
  pg.locator('#g').fill('0.99');pg.locator('#s').fill('1');pg.locator('#n').fill('2000');pg.locator('#run').click();assert pg.locator('#grid .cell').count()==6
  pg.locator('#g').fill('.9');pg.locator('#s').fill('.2');pg.locator('#n').fill('100');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
