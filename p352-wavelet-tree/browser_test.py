import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert 'kth 3；值 7 出现 1 次' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('-10000,10000,-10000');pg.locator('#l').fill('0');pg.locator('#r').fill('3');pg.locator('#k').fill('1');pg.locator('#v').fill('-10000');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert 'kth -10000；值 -10000 出现 2 次' in pg.locator('#result').inner_text()
  pg.locator('#r').fill('0');pg.locator('#run').click();assert '空区间无定义' in pg.locator('#result').inner_text()
  pg.locator('#r').fill('4');pg.locator('#run').click();assert '半开' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('6,2,0,7,9,3,1,8,5,4');pg.locator('#l').fill('2');pg.locator('#r').fill('8');pg.locator('#k').fill('2');pg.locator('#v').fill('7');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
