import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert 'LIS 长度 4' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('4,3,2,1');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert 'LIS 长度 1' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('1,1,1');pg.locator('#run').click();assert 'LIS 长度 1' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('1,,2');pg.locator('#run').click();assert '整数' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('');pg.locator('#run').click();assert 'LIS 长度 0' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('5,2,8,6,3,6,9,7');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
