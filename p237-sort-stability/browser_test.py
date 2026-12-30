import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#data').fill('2,2,1');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '快排本次稳定 否' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('1,,2');pg.locator('#run').click();assert '必须' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('');pg.locator('#run').click();assert '归并稳定 是' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('24');pg.locator('#gen').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
