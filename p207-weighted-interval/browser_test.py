import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#data').fill('0,2,5\n2,4,6\n0,4,10');pg.locator('#run').click();assert '最大价值 11' in pg.locator('#result').inner_text()
  pg.locator('#mode').select_option('closed');pg.locator('#run').click();assert '最大价值 10' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('2,1,5');pg.locator('#run').click();assert '正持续' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('0,1,-1');pg.locator('#run').click();assert '空集' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('0,2,5\n2,4,6\n0,4,10');pg.locator('#mode').select_option('half');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
