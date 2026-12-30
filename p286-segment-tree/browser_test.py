import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '最小 -1；最大 9' in pg.locator('#result').inner_text()
  pg.locator('#update').click();pg.locator('#run').click();assert '最小 2；最大 9' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('3,1');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '先建树' in pg.locator('#err').inner_text()
  pg.locator('#build').click();pg.locator('#l').fill('0');pg.locator('#r').fill('1');pg.locator('#run').click();assert '最小 1；最大 3' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('7,2,4,-1,9,3');pg.locator('#build').click();pg.locator('#l').fill('1');pg.locator('#r').fill('4');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
