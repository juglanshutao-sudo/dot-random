import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda error:errors.append(str(error)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#detail tbody tr').count()==1000
  pg.locator('#mode').select_option('remove');assert pg.locator('#metrics').inner_text()=='';pg.locator('#run').click();assert all('B →' in t for t in pg.locator('#detail .changed td:nth-child(3)').all_inner_texts())
  pg.locator('#v').fill('');pg.locator('#run').click();assert '填写' in pg.locator('#err').inner_text()
  pg.locator('#v').fill('4');pg.locator('#seed').fill('0');pg.locator('#run').click();assert pg.locator('#detail tbody tr').count()==1000
  assert not errors,errors;assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
