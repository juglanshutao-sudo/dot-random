import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '查询 存在' in pg.locator('#result').inner_text()
  pg.locator('#text').fill('猫😀猫');pg.locator('#q').fill('猫猫');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '不同非空子串 5' in pg.locator('#result').inner_text();assert '查询 不存在' in pg.locator('#result').inner_text()
  pg.locator('#text').fill('');pg.locator('#q').fill('');pg.locator('#run').click();assert '非空子串 0' in pg.locator('#result').inner_text();assert '查询 存在' in pg.locator('#result').inner_text()
  pg.locator('#text').fill('ababa猫😀猫');pg.locator('#q').fill('aba');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
