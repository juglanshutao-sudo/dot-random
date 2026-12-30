import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '中位数 4.5 · 合并核对 4.5' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('');pg.locator('#b').fill('1,1,9');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#aa').inner_html()==''
  pg.locator('#go').click();assert '中位数 1' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('2,1');pg.locator('#go').click();assert '非降序' in pg.locator('#err').inner_text()
  pg.locator('#a').fill(','.join(['-1000000000']*100));pg.locator('#b').fill(','.join(['1000000000']*100));pg.locator('#go').click();assert '中位数 0' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('1,3,8');pg.locator('#b').fill('2,4,5,9,11');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
