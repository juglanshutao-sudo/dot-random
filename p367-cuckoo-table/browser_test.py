import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '失败回滚 1' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('2');pg.locator('#data').fill('0,4,8,0');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '成功 2；失败回滚 1；重复 1' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('1');pg.locator('#run').click();assert '容量' in pg.locator('#err').inner_text() or '每表' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('4');pg.locator('#data').fill('0,16,32,1,2,5,0');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
