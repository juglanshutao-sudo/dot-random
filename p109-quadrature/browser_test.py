import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#table tbody tr').count()==9
  pg.locator('#f').select_option('cusp');pg.locator('#n').fill('64');pg.locator('#run').click();assert '65' in pg.locator('#metrics').inner_text()
  pg.locator('#n').fill('3');pg.locator('#run').click();assert '偶数' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('32');pg.locator('#run').click();assert pg.locator('#plot polygon').count()==32
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
