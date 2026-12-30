import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '前缀命中 5' in pg.locator('#info').inner_text()
  pg.locator('#word').fill('🐦');pg.locator('#remove').click();pg.locator('#exact').click();assert '未精确' in pg.locator('#info').inner_text()
  pg.locator('#prefix').click();assert pg.locator('#results').inner_text()=='🐦车'
  pg.locator('#word').fill('');pg.locator('#add').click();assert 'Unicode' in pg.locator('#err').inner_text()
  pg.locator('#prefix').click();assert '前缀命中 8' in pg.locator('#info').inner_text()
  pg.locator('#reset').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
