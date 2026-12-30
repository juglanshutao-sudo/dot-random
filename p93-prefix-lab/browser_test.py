import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda error:errors.append(str(error)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#text').fill('aaaa');pg.locator('#pattern').fill('aa');assert not pg.locator('#positions').inner_text();pg.locator('#run').click();assert pg.locator('#positions').inner_text()=='0, 1, 2'
  pg.locator('#pattern').fill('');pg.locator('#run').click();assert '1–500' in pg.locator('#err').inner_text()
  pg.locator('#seed').fill('0');pg.locator('#type').select_option('repeat');pg.locator('#generate').click();assert pg.locator('#positions').inner_text()=='无匹配'
  assert not errors,errors;assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
