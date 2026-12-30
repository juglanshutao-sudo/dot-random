import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '全部合法' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('3');pg.locator('#edges').fill('1-2,2-3,1-3');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#graphs').inner_text()==''
  pg.locator('#go').click();assert '最优 3 色' in pg.locator('#result').inner_text()
  pg.locator('#edges').fill('1-1');pg.locator('#go').click();assert '不同' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('9');pg.locator('#density').fill('100');pg.locator('#generate').click();assert '最优 9 色' in pg.locator('#result').inner_text();assert pg.locator('#graphs circle').count()==27;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('7');pg.locator('#density').fill('50');pg.locator('#seed').fill('4');pg.locator('#edges').fill('1-2,1-3,2-3,2-4,3-5,4-5,4-6,5-7,6-7');pg.locator('#go').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
