import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '一致：是' in pg.locator('#summary').inner_text()
  pg.locator('#step').fill('0');assert '当前 0' in pg.locator('#am').inner_text()
  pg.locator('#type').select_option('blocks');pg.locator('#seed').fill('0');pg.locator('#run').click();assert '一致：是' in pg.locator('#summary').inner_text()
  pg.locator('#n').fill('');pg.locator('#run').click();assert '填写' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('12');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
