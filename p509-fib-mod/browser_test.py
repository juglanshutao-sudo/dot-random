import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '三算法完全一致' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('10');pg.locator('#m').fill('1000');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#cards').inner_text()==''
  pg.locator('#go').click();assert ' = 55' in pg.locator('#result').inner_text();pg.locator('#which').select_option('matrix');assert 'Qᵏ 四项' in pg.locator('#trace').inner_text()
  pg.locator('#m').fill('0');pg.locator('#go').click();assert '模数m' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('100000');pg.locator('#m').fill('9'*60);pg.locator('#go').click();assert '三算法完全一致' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('10000');pg.locator('#m').fill('1000000007');pg.locator('#which').select_option('doubling');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
