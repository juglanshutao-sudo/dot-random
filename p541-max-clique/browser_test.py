import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最大团 3' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('14');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#graph').inner_html()==''
  pg.locator('#d').fill('100');pg.locator('#gen').click();assert '最大团 14' in pg.locator('#result').inner_text();assert '16384' in pg.locator('#metrics').inner_text()
  pg.locator('#d').fill('0');pg.locator('#gen').click();assert '最大团 1' in pg.locator('#result').inner_text()
  pg.locator('#e').fill('0 14');pg.locator('#go').click();assert '范围' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('6');pg.locator('#e').fill('0 1\n0 2\n1 2\n2 3\n3 4\n4 5\n2 4');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
