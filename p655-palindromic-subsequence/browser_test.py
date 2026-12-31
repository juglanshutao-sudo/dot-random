import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最长长度 5' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('甲🐈乙🐈甲');assert '输入已变更' in pg.locator('#result').inner_text();assert not pg.locator('#table').inner_text();pg.locator('#go').click();assert '最长长度 5' in pg.locator('#result').inner_text();assert '甲🐈乙🐈甲' in pg.locator('#witness').inner_text()
  pg.locator('#a').fill('');pg.locator('#go').click();assert '最长长度 0' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('a'*61);pg.locator('#go').click();assert '60' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('a'*60);pg.locator('#go').click();assert '最长长度 60' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('character');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
