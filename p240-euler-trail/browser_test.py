import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '欧拉回路；使用 6' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('0,1\n1,2');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '欧拉通路；使用 2' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('0,0\n1,1');pg.locator('#run').click();assert '不连通' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('0,0\n0,1\n0,1');pg.locator('#run').click();assert '欧拉回路；使用 3' in pg.locator('#result').inner_text();assert '0: 4' in pg.locator('#degrees').inner_text()
  pg.locator('#data').fill('0,1\n1,2\n2,0\n0,3\n3,4\n4,0');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
