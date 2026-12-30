import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#registers .reg').count()==64
  pg.locator('#n').fill('0');pg.locator('#run').click();assert '无定义' in pg.locator('#metrics').inner_text() and '空桶 64' in pg.locator('#detail').inner_text()
  pg.locator('#n').fill('128');pg.locator('#p').select_option('8');pg.locator('#type').select_option('repeat');pg.locator('#run').click();assert 'Linear counting' in pg.locator('#metrics').inner_text() and pg.locator('#registers .reg').count()==256
  pg.locator('#seed').fill('');pg.locator('#run').click();assert '请输入' in pg.locator('#err').inner_text()
  pg.locator('#seed').fill('5');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
