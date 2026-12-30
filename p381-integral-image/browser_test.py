import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '逐项 一致' in pg.locator('#result').inner_text()
  pg.locator('#q').fill('0');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '查询 0；逐项 一致' in pg.locator('#result').inner_text()
  pg.locator('#q').fill('1');pg.locator('#area').select_option('small');pg.locator('#run').click();assert '查询 1' in pg.locator('#result').inner_text()
  pg.locator('#w').fill('0');pg.locator('#run').click();assert '宽高' in pg.locator('#err').inner_text()
  pg.locator('#w').fill('64');pg.locator('#h').fill('64');pg.locator('#q').fill('2000');pg.locator('#run').click();assert '查询 2000' in pg.locator('#result').inner_text()
  pg.locator('#w').fill('24');pg.locator('#h').fill('24');pg.locator('#q').fill('25');pg.locator('#area').select_option('large');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
