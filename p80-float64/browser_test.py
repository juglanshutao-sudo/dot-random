import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda error:errors.append(str(error)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#hex').input_value()=='3fb999999999999a';assert '180143985094819840' in pg.locator('#error').inner_text()
  pg.locator('[data-v="-0"]').click();assert pg.locator('#hex').input_value()=='8000000000000000'
  pg.locator('#bits button').first.click();assert pg.locator('#hex').input_value()=='0000000000000000'
  pg.locator('[data-v="9007199254740993"]').click();assert '中点' in pg.locator('#round').inner_text()
  pg.locator('#hex').fill('7ff0000000000001');pg.locator('#decode').click();assert pg.locator('#kind').inner_text()=='NaN'
  pg.locator('#decimal').fill('');pg.locator('#convert').click();assert '无效' in pg.locator('#err').inner_text()
  pg.locator('[data-v="5e-324"]').click();assert pg.locator('#kind').inner_text()=='次正规数'
  pg.locator('[data-v="0.1"]').click();assert not errors,errors;assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
