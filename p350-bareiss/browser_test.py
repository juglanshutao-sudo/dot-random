import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#data').fill('0,1\n1,0');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert pg.locator('#result').inner_text()=='det = -1';assert '交换行' in pg.locator('#steps').inner_text()
  pg.locator('#data').fill('1,2\n2,4');pg.locator('#run').click();assert pg.locator('#result').inner_text()=='det = 0'
  pg.locator('#data').fill('1,2');pg.locator('#run').click();assert '方阵' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('9'*30+',0\n0,'+'9'*30);pg.locator('#run').click();assert 'det =' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.locator('#data').fill('0,2,1\n1,3,4\n2,1,5');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
