import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#result').inner_text()=='可满足 SAT'
  pg.locator('#data').fill('1,1\n-1,-1');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert 'UNSAT' in pg.locator('#result').inner_text();assert '1 → -1' in pg.locator('#cert').inner_text()
  pg.locator('#data').fill('0,1');pg.locator('#run').click();assert '越界' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('');pg.locator('#run').click();assert pg.locator('#result').inner_text()=='可满足 SAT'
  pg.locator('#data').fill('1,2\n-1,3\n-2,-3');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
