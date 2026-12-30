import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '比较 24 次；阶段 6' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('2,1');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '输出 1, 2' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('1,2,3');pg.locator('#run').click();assert '2幂' in pg.locator('#err').inner_text()
  pg.locator('#data').fill(','.join(str(i) for i in range(63,-1,-1)));pg.locator('#run').click();assert '阶段 21' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.locator('#data').fill('7,2,5,1,4,3,8,6');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
