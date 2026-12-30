import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import math
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#r').input_value()=='13'
  pg.locator('#n').fill('100');pg.locator('#r').fill(str(math.factorial(100)-1));assert pg.locator('#result').inner_text()=='';pg.locator('#unrank').click();assert pg.locator('#perm').input_value().startswith('99,98,97');assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.locator('#rank').click();assert pg.locator('#r').input_value()==str(math.factorial(100)-1)
  pg.locator('#perm').fill('0,0');pg.locator('#rank').click();assert '各一次' in pg.locator('#err').inner_text()
  pg.locator('#perm').fill('');pg.locator('#rank').click();assert pg.locator('#r').input_value()=='0'
  pg.locator('#perm').fill('2,0,3,1');pg.locator('#rank').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
