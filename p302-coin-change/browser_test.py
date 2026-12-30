import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert 'DP 2；贪心 3' in pg.locator('#result').inner_text()
  pg.locator('#coins').fill('3,4');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '未完成' in pg.locator('#result').inner_text()
  pg.locator('#coins').fill('4,6');pg.locator('#n').fill('5');pg.locator('#run').click();assert 'DP 无解' in pg.locator('#result').inner_text()
  pg.locator('#coins').fill('0,1');pg.locator('#run').click();assert '正整数' in pg.locator('#err').inner_text()
  pg.locator('#coins').fill('1,3,4');pg.locator('#n').fill('6');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
