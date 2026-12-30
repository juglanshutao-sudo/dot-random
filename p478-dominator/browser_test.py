import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '可达 5/6' in pg.locator('#result').inner_text();assert '不适用' in pg.locator('#table').inner_text()
  pg.locator('#pick').select_option('0');assert '1, 2, 3, 4, 5' in pg.locator('#table').inner_text()
  pg.locator('#root').fill('6');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#graphs').inner_text()==''
  pg.locator('#go').click();assert '可达 4/6' in pg.locator('#result').inner_text()
  pg.locator('#edges').fill('0>1');pg.locator('#go').click();assert '边端点' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('16');pg.locator('#root').fill('1');pg.locator('#edges').fill(','.join(f'{i}>{i+1}' for i in range(1,16)));pg.locator('#go').click();assert '可达 16/16' in pg.locator('#result').inner_text();assert pg.locator('#graphs circle').count()==32;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('6');pg.locator('#edges').fill('1>2,1>3,2>4,3>4,4>2,4>5,6>4');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
