import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最少支配点 2 · 独立穷举 2' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('-1,0,0,0');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#graph').inner_html()==''
  pg.locator('#go').click();assert '最少支配点 1' in pg.locator('#result').inner_text() and '选中节点：0' in pg.locator('#chosen').inner_text()
  pg.locator('#a').fill('-1');pg.locator('#go').click();assert '最少支配点 1' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('-1,2,1');pg.locator('#go').click();assert '成环' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('14');pg.locator('#gen').click();assert '独立穷举' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('-1,0,1,2,3,4');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
