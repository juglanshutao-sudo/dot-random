import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '稳定性均核对一致' in pg.locator('#result').inner_text();assert pg.locator('#items .chip').first.inner_text()=='-2147483648#5'
  pg.locator('#which').select_option('merge');assert pg.locator('#items .chip').first.inner_text()=='-2147483648#5'
  pg.locator('#keys').fill('2,-1,2,-1');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#items').inner_text()==''
  pg.locator('#go').click();assert [x.inner_text() for x in pg.locator('#items .chip').all()]==['-1#1','-1#3','2#0','2#2']
  pg.locator('#keys').fill('2147483648');pg.locator('#go').click();assert '32位整数' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('2048');pg.locator('#generate').click();assert '2048 项' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#keys').fill('3,-1,3,0,-1,-2147483648,2147483647,3');pg.locator('#which').select_option('radix');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
