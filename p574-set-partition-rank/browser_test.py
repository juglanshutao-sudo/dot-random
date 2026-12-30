import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert 'Bell(4) = 15' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('3');pg.locator('#r').fill('4');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#groups').inner_html()==''
  pg.locator('#unrank').click();assert pg.locator('#a').input_value()=='0,1,2';assert '排名 4' in pg.locator('#result').inner_text()
  pg.locator('#r').fill('5');pg.locator('#unrank').click();assert '排名必须' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('25');pg.locator('#r').fill('0');pg.locator('#unrank').click();assert '4638590332229999353' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('0');pg.locator('#r').fill('0');pg.locator('#unrank').click();assert 'Bell(0) = 1' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('4');pg.locator('#a').fill('0,1,0,2');pg.locator('#rank').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
