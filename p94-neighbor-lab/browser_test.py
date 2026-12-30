import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda error:errors.append(str(error)));pg.goto(Path('index.html').resolve().as_uri())
  assert '同一最近点' in pg.locator('#metrics').inner_text()
  pg.locator('#x').fill('0');pg.locator('#y').fill('0');pg.locator('#query').click();assert '是' in pg.locator('#metrics').inner_text()
  pg.locator('#plot').click(position={'x':100,'y':100});assert '是' in pg.locator('#metrics').inner_text()
  pg.locator('#seed').fill('0');pg.locator('#type').select_option('line');pg.locator('#generate').click();assert '是' in pg.locator('#metrics').inner_text()
  pg.locator('#n').fill('');pg.locator('#generate').click();assert '请输入' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('120');pg.locator('#generate').click()
  assert not errors,errors;assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
