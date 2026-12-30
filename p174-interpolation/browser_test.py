import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#median').click();assert '一致：是' in pg.locator('#check').inner_text()
  pg.locator('#type').select_option('extreme');pg.locator('#generate').click();pg.locator('#median').click();assert '退化切换 是' in pg.locator('#ip').inner_text()
  pg.locator('#key').fill('');pg.locator('#run').click();assert '请输入' in pg.locator('#err').inner_text()
  pg.locator('#key').fill('0');pg.locator('#run').click();assert '命中索引 0' in pg.locator('#ip').inner_text()
  pg.locator('#type').select_option('uniform');pg.locator('#generate').click();pg.locator('#median').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
