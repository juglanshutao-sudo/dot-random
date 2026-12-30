import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda error:errors.append(str(error)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#table tbody tr').count()==128
  pg.locator('#collision').click();assert '真实 0，估计 4096' in pg.locator('#detail').inner_text()
  pg.locator('#w').fill('');assert pg.locator('#chart').inner_html()=='';pg.locator('#run').click();assert '填写' in pg.locator('#err').inner_text()
  pg.locator('#w').fill('32');pg.locator('#seed').fill('0');pg.locator('#run').click();pg.locator('#key').fill('128');assert '0–127' in pg.locator('#detail').inner_text()
  pg.locator('#key').fill('0');assert not errors,errors;assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
