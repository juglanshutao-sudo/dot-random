import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '独立核对一致' in pg.locator('#result').inner_text()
  pg.locator('#negative').click();assert '最大和 -2 · 坐标 (1, 2, 1, 2)' in pg.locator('#result').inner_text()
  pg.locator('#matrix').fill('0,0\n0,0');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#grid').inner_text()==''
  pg.locator('#go').click();assert '最大和 0 · 坐标 (1, 1, 1, 1)' in pg.locator('#result').inner_text()
  pg.locator('#matrix').fill('1,2\n3');pg.locator('#go').click();assert '每行等长' in pg.locator('#err').inner_text()
  pg.locator('#matrix').fill('\n'.join([','.join(['10000']*20)]*20));pg.locator('#go').click();assert '最大和 4000000' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#matrix').fill('1,-2,3,-4\n-5,6,7,-3\n2,-1,4,-2\n-2,3,-5,1');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
