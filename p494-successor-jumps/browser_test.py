import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '周期分解核对一致' in pg.locator('#result').inner_text()
  pg.locator('#k').fill('0');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#route').inner_text()==''
  pg.locator('#go').click();assert '终点 1 · 跳转 0' in pg.locator('#result').inner_text()
  pg.locator('#f').fill('2');pg.locator('#go').click();assert '后继表' in pg.locator('#err').inner_text()
  pg.locator('#f').fill(','.join(str(i%24+1) for i in range(1,25)));pg.locator('#k').fill('9'*60);pg.locator('#go').click();assert '周期分解核对一致' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#f').fill('2,3,4,2,3,6');pg.locator('#k').fill('10000000000000000000000000001');pg.locator('#go').click();pg.locator('#level').select_option('3');assert '2^3' in pg.locator('#table').inner_text();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
