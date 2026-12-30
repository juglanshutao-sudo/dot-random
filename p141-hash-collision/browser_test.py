import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#linear .slot').count()==32
  pg.locator('#n').select_option('32');pg.locator('#type').select_option('collision');pg.locator('#run').click();pg.locator('#insert').click();assert '满表失败 32次' in pg.locator('#op').inner_text() and '新插入' in pg.locator('#op').inner_text()
  pg.locator('#find').click();assert '未中 32次' in pg.locator('#op').inner_text() and '命中' in pg.locator('#op').inner_text()
  pg.locator('#seed').fill('');pg.locator('#run').click();assert '请输入' in pg.locator('#err').inner_text();pg.locator('#seed').fill('0');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
