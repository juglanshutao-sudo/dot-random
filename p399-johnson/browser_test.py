import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '无负环' in pg.locator('#result').inner_text();assert '0 → 1 → 2 → 3' in pg.locator('#pathout').inner_text()
  pg.locator('#data').fill('3,4,-2\n4,3,1');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '检测到负环' in pg.locator('#result').inner_text();assert pg.locator('#dist').inner_text()==''
  pg.locator('#data').fill('0,1,-2');pg.locator('#run').click();pg.locator('#t').fill('4');pg.locator('#path').click();assert '不可达' in pg.locator('#pathout').inner_text()
  pg.locator('#data').fill('0,1,2\n1,2,-3\n0,2,2\n2,3,4\n3,1,1');pg.locator('#t').fill('3');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
