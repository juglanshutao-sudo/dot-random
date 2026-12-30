import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '稳定配对 1；阻塞对 0；最大基数 2' in pg.locator('#result').inner_text()
  pg.locator('#left').fill('0,1\n1,0');assert pg.locator('#result').inner_text()=='';pg.locator('#right').fill('0,1\n1,0');pg.locator('#run').click();assert '稳定配对 2' in pg.locator('#result').inner_text()
  pg.locator('#left').fill('0,0');pg.locator('#run').click();assert '重复' in pg.locator('#err').inner_text()
  pg.locator('#left').fill('-');pg.locator('#right').fill('-');pg.locator('#run').click();assert '稳定配对 0' in pg.locator('#result').inner_text()
  pg.locator('#left').fill('0,1\n0');pg.locator('#right').fill('0,1\n0');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
