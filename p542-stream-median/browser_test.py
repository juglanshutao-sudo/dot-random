import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '中位数 5.5' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('1,5,3,9');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#lo').inner_text()==''
  pg.locator('#go').click();assert '中位数 4' in pg.locator('#result').inner_text();pg.locator('#prev').click();assert '中位数 3' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('1.2');pg.locator('#go').click();assert '整数' in pg.locator('#err').inner_text()
  pg.locator('#a').fill(','.join(['1000000000']*200));pg.locator('#go').click();assert '中位数 1000000000' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('8,2,12,3,3,-4,10,15');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
