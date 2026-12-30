import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '独立枚举核验' in pg.locator('#result').inner_text()
  pg.locator('#w').fill('0,0,0');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#graphs').inner_text()==''
  pg.locator('#go').click();assert 'DP最优 0' in pg.locator('#result').inner_text();assert '未定义' in pg.locator('#graphs').inner_text()
  pg.locator('#w').fill('-1');pg.locator('#go').click();assert '非负' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('10');pg.locator('#generate').click();assert '16796 棵形状' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#w').fill('1,10,2,9,1,4,1');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
