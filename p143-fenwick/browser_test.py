import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#update').click();assert '5→6→8' in pg.locator('#info').inner_text()
  pg.locator('#i').fill('7');pg.locator('#prefix').click();assert '前缀和 38' in pg.locator('#info').inner_text()
  pg.locator('#i').fill('4');pg.locator('#r').fill('6');pg.locator('#range').click();assert '区间和 25' in pg.locator('#info').inner_text()
  pg.locator('#i').fill('0');pg.locator('#update').click();assert '索引' in pg.locator('#err').inner_text();pg.locator('#prefix').click();assert '前缀和 0' in pg.locator('#info').inner_text()
  pg.locator('#i').fill('5');pg.locator('#prefix').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
