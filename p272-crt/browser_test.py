import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '周期 126' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('2,4\n3,6');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '无解' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('1,0');pg.locator('#run').click();assert '正模数' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('1,'+'9'*100+'\n1,'+'8'*100);pg.locator('#run').click();assert '最小非负解 1' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.locator('#data').fill('2,6\n5,9\n-4,7');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
