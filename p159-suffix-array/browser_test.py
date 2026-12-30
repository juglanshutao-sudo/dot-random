import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '匹配位置：1, 3' in pg.locator('#info').inner_text()
  pg.locator('#next').click();assert '下界' in pg.locator('#event').inner_text()
  pg.locator('#text').fill('🐦a🐦a');pg.locator('#pattern').fill('🐦a');pg.locator('#run').click();assert '匹配位置：0, 2' in pg.locator('#info').inner_text()
  pg.locator('#pattern').fill('');pg.locator('#run').click();assert '空模式' in pg.locator('#err').inner_text()
  pg.locator('#text').fill('banana');pg.locator('#pattern').fill('ana');pg.locator('#run').click();pg.locator('#next').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
