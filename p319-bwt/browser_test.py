import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#bwt').input_value()=='annb$aa'
  pg.locator('#decode').click();assert pg.locator('#text').input_value()=='banana'
  pg.locator('#text').fill('aaaa');assert pg.locator('#result').inner_text()=='';pg.locator('#encode').click();pg.locator('#decode').click();assert pg.locator('#text').input_value()=='aaaa'
  pg.locator('#bwt').fill('$$');pg.locator('#decode').click();assert '唯一' in pg.locator('#err').inner_text()
  pg.locator('#text').fill('a'*256);pg.locator('#encode').click();pg.locator('#decode').click();assert pg.locator('#text').input_value()=='a'*256;assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.locator('#text').fill('banana');pg.locator('#encode').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
