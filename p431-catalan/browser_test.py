import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '排名 1 / 共 5 项' in pg.locator('#result').inner_text()
  pg.locator('#word').fill(')(');assert pg.locator('#result').inner_text()=='';pg.locator('#go').click();assert '未平衡' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('0');pg.locator('#r').fill('0');pg.locator('#unrank').click();assert '空串' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('100');pg.locator('#r').fill('0');pg.locator('#unrank').click();assert '(' *100+')'*100 in pg.locator('#result').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#word').fill('(()())');pg.locator('#go').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
