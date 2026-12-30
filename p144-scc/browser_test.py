import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '分量 4 个' in pg.locator('#summary').inner_text()
  pg.locator('#algo').select_option('k');pg.locator('#step').fill('1');assert '完成顶点' in pg.locator('#event').inner_text()
  pg.locator('#edges').fill('');pg.locator('#run').click();assert '分量 6 个' in pg.locator('#summary').inner_text()
  pg.locator('#edges').fill('0>9');pg.locator('#run').click();assert '非法' in pg.locator('#err').inner_text()
  pg.locator('#edges').fill('0>1,1>0,1>2,2>3,3>2,3>4,4>4');pg.locator('#run').click();pg.locator('#algo').select_option('t')
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
