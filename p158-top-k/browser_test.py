import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#table tbody tr').count()==50
  pg.locator('#k').fill('0');pg.locator('#run').click();assert pg.locator('#table tbody tr').count()==0
  pg.locator('#k').fill('9');pg.locator('#n').fill('5');pg.locator('#type').select_option('ties');pg.locator('#run').click();assert pg.locator('#table tbody tr').count()==5
  pg.locator('#k').fill('');pg.locator('#run').click();assert '请输入' in pg.locator('#err').inner_text()
  pg.locator('#k').fill('50');pg.locator('#n').fill('500');pg.locator('#run').click();assert '一致：是' in pg.locator('#check').inner_text()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
