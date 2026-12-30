import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '排序核对' in pg.locator('#result').inner_text()
  pg.locator('#type').select_option('duplicate');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();pg.locator('#policy').select_option('random');assert pg.locator('#trace tr').count()>1
  pg.locator('#k').fill('128');pg.locator('#run').click();assert '非法' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('2048');pg.locator('#k').fill('2047');pg.locator('#type').select_option('sorted');pg.locator('#run').click();assert '排序核对' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('128');pg.locator('#k').fill('127');pg.locator('#run').click();pg.locator('#policy').select_option('first')
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
