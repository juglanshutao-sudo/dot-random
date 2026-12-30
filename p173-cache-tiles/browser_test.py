import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '160 次缺失' in pg.locator('#naive').inner_text() and '80 次缺失' in pg.locator('#blocked').inner_text()
  pg.locator('#n').fill('5');pg.locator('#b').fill('3');pg.locator('#run').click();assert '相同：是' in pg.locator('#check').inner_text()
  pg.locator('#cap').fill('0');pg.locator('#run').click();assert '非法' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('8');pg.locator('#b').fill('4');pg.locator('#cap').fill('16');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
