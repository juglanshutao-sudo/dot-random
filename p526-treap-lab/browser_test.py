import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '4 个键' in pg.locator('#result').inner_text()
  pg.locator('#pick').select_option('6');assert pg.locator('#graphs .card').count()==3
  pg.locator('#ops').fill('+ 1\n+ 1\n? 1\n- 1');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#graphs').inner_text()==''
  pg.locator('#go').click();assert '0 个键' in pg.locator('#result').inner_text();assert '重复' in pg.locator('#trace').inner_text()
  pg.locator('#ops').fill('x 1');pg.locator('#go').click();assert '每行' in pg.locator('#err').inner_text()
  pg.locator('#ops').fill('\n'.join(f'+ {i}' for i in range(32)));pg.locator('#go').click();assert '32 个键' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#ops').fill('+ 5\n+ 2\n+ 9\n+ 7\n+ 1\n? 7\nsplit 5\n- 9');pg.locator('#go').click();pg.locator('#pick').select_option('6');assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
