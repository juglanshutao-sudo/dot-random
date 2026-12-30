import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '最小总成本 5' in pg.locator('#result').inner_text() and '通过' in pg.locator('#cert').inner_text()
  pg.locator('#step').fill('0');assert '初始' in pg.locator('#event').inner_text()
  pg.locator('#data').fill('-5,0\n0,-2');pg.locator('#run').click();assert '最小总成本 -7' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('1,2\n3');pg.locator('#run').click();assert '方阵' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('4,1,3\n2,0,5\n3,2,2');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
