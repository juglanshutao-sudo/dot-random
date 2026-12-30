from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert 'L = 2' in pg.locator('#result').inner_text();assert pg.locator('#chips .future').count()==8
  pg.locator('#seq').fill('0, 0, 0');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#chips').inner_text()==''
  pg.locator('#go').click();assert 'L = 0' in pg.locator('#result').inner_text()
  pg.locator('#p').select_option('2');pg.locator('#seq').fill('0,0,1');pg.locator('#go').click();assert 'L = 3' in pg.locator('#result').inner_text()
  pg.locator('#seq').fill('2');pg.locator('#go').click();assert '各项必须' in pg.locator('#err').inner_text()
  pg.locator('#p').select_option('101');pg.locator('#seq').fill(', '.join(str((i*i)%101) for i in range(64)));pg.locator('#n').fill('32');pg.locator('#go').click();assert 'L = 3' in pg.locator('#result').inner_text();assert pg.locator('#chips .future').count()==32;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#p').select_option('7');pg.locator('#n').fill('8');pg.locator('#preset').click();assert 'L = 2' in pg.locator('#result').inner_text()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
