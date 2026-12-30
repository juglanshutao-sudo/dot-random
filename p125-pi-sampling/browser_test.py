import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#uniform circle').count()==256 and pg.locator('#stratified circle').count()==256
  pg.locator('#seed').fill('0');pg.locator('#m').select_option('8');pg.locator('#run').click();assert pg.locator('#uniform circle').count()==64
  pg.locator('#seed').fill('');pg.locator('#run').click();assert '请输入' in pg.locator('#err').inner_text()
  pg.locator('#seed').fill('8');pg.locator('#m').select_option('16');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
