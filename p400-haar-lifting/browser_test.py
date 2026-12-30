import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#inverse').click();assert pg.locator('#data').input_value()=='8,9,7,6,-3,-6,-4,-1'
  pg.locator('#data').fill('0,-1');pg.locator('#l').fill('1');assert pg.locator('#result').inner_text()=='';pg.locator('#forward').click();assert pg.locator('#coeff').input_value()=='-1,-1';pg.locator('#inverse').click();assert pg.locator('#data').input_value()=='0,-1'
  pg.locator('#l').fill('2');pg.locator('#forward').click();assert '层数' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('9'*30+',-'+ '9'*30);pg.locator('#l').fill('1');pg.locator('#forward').click();pg.locator('#inverse').click();assert pg.locator('#data').input_value()=='9'*30+',-'+ '9'*30;assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.locator('#data').fill('8,9,7,6,-3,-6,-4,-1');pg.locator('#l').fill('3');pg.locator('#forward').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
