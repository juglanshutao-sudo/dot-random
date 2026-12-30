from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '双算法逐位一致' in pg.locator('#result').inner_text()
  pg.locator('#weights').fill('2');pg.locator('#t').fill('4');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#hex').inner_text()==''
  pg.locator('#go').click();assert '不可达' in pg.locator('#result').inner_text()
  pg.locator('#weights').fill('2,2');pg.locator('#go').click();assert '目标 4 可达' in pg.locator('#result').inner_text()
  pg.locator('#weights').fill('-1');pg.locator('#go').click();assert '非负整数' in pg.locator('#err').inner_text()
  pg.locator('#t').fill('8192');pg.locator('#n').fill('96');pg.locator('#generate').click();assert '双算法逐位一致' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#weights').fill('2, 3, 7, 11, 18, 22, 41, 51');pg.locator('#t').fill('64');pg.locator('#go').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
