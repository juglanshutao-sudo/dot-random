import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#chain').click();assert '最大深度 11' in pg.locator('#info').inner_text()
  pg.locator('#find').click();assert '最大深度 1' in pg.locator('#info').inner_text()
  pg.locator('#reset').click();pg.locator('#union').click();assert '集合数 11' in pg.locator('#info').inner_text()
  pg.locator('#a').fill('12');pg.locator('#find').click();assert '无效' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('0');pg.locator('#balanced').click();pg.locator('#find').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
