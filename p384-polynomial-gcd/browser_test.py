import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert 'GCD系数 [1, 1]' in pg.locator('#result').inner_text()
  pg.locator('#p').fill('4');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '素数' in pg.locator('#err').inner_text()
  pg.locator('#p').fill('7');pg.locator('#a').fill('2,4');pg.locator('#b').fill('0');pg.locator('#run').click();assert 'GCD系数 [4, 1]' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('');pg.locator('#run').click();assert '零多项式' in pg.locator('#result').inner_text()
  pg.locator('#p').fill('5');pg.locator('#a').fill('2,3,1');pg.locator('#b').fill('3,4,1');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
