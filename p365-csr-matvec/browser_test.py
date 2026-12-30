import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '逐项输出 一致' in pg.locator('#result').inner_text()
  pg.locator('#p').fill('0');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '非零 0 /' in pg.locator('#result').inner_text()
  pg.locator('#p').fill('1');pg.locator('#run').click();assert '实际率 100.00%' in pg.locator('#result').inner_text()
  pg.locator('#m').fill('0');pg.locator('#run').click();assert '行列' in pg.locator('#err').inner_text()
  pg.locator('#m').fill('64');pg.locator('#n').fill('64');pg.locator('#run').click();assert '4096 / 4096' in pg.locator('#result').inner_text()
  pg.locator('#m').fill('24');pg.locator('#n').fill('24');pg.locator('#p').fill('.7');pg.locator('#type').select_option('band');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
