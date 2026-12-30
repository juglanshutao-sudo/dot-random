import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '奇圈长度 3' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('0,1\n1,2');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert pg.locator('#result').inner_text()=='是二分图'
  pg.locator('#data').fill('4,4');pg.locator('#run').click();assert '奇圈长度 1' in pg.locator('#result').inner_text();assert '4 → 4' in pg.locator('#cycle').inner_text()
  pg.locator('#data').fill('0,5');pg.locator('#run').click();assert '越界' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('0,1\n1,2\n2,0\n3,4');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
