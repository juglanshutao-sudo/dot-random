import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert 'LCA = 0' in pg.locator('#result').inner_text()
  pg.locator('#p').fill('-1,2,1');assert pg.locator('#result').inner_text()=='';pg.locator('#u').fill('1');pg.locator('#v').fill('2');pg.locator('#go').click();assert '环' in pg.locator('#err').inner_text()
  pg.locator('#p').fill('-1,'+','.join(map(str,range(99))));pg.locator('#u').fill('1');pg.locator('#v').fill('99');pg.locator('#go').click();assert 'LCA = 1' in pg.locator('#result').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#p').fill('-1,0,0,1,1,2,5');pg.locator('#u').fill('4');pg.locator('#v').fill('6');pg.locator('#go').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
