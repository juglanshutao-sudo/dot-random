import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda error:errors.append(str(error)));pg.goto(Path('index.html').resolve().as_uri())
  assert '无错' in pg.locator('#verdict').inner_text()
  pg.locator('#received button').nth(7).click();assert '第 8 位' in pg.locator('#verdict').inner_text()
  pg.locator('#received button').nth(1).click();assert '双错' in pg.locator('#verdict').inner_text();assert '不提供' in pg.locator('#corrected').inner_text()
  pg.locator('#received button').nth(2).click();assert '超过' in pg.locator('#warning').inner_text()
  pg.locator('#data').fill('10');pg.locator('#encode').click();assert '4位' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('1011');pg.locator('#encode').click();pg.locator('#received button').nth(4).click();assert '第 5 位' in pg.locator('#verdict').inner_text()
  assert not errors,errors;assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
