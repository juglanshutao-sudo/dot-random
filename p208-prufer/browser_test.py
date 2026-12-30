import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '1, 1, 3' in pg.locator('#result').inner_text();pg.locator('#next').click();assert '最小叶 0' in pg.locator('#event').inner_text()
  pg.locator('#example').click();pg.locator('#step').fill(pg.locator('#step').get_attribute('max'));assert pg.locator('#graph line').count()==4
  pg.locator('#n').fill('2');pg.locator('#data').fill('');pg.locator('#run').click();assert '0-1' in pg.locator('#result').inner_text()
  pg.locator('#data').fill('0');pg.locator('#run').click();assert '序列长度' in pg.locator('#err').inner_text();pg.locator('#example').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
