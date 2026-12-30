import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#decode').click();assert pg.locator('#text').input_value()=='ABAC'
  pg.locator('#code').fill('2/10');pg.locator('#n').fill('1');assert pg.locator('#result').inner_text()=='';pg.locator('#decode').click();assert pg.locator('#text').input_value()=='B'
  pg.locator('#code').fill('1/1');pg.locator('#decode').click();assert '代码分数' in pg.locator('#err').inner_text()
  pg.locator('#text').fill('');pg.locator('#encode').click();pg.locator('#decode').click();assert '（空）' in pg.locator('#result').inner_text()
  pg.locator('#text').fill('C'*128);pg.locator('#a').fill('1000');pg.locator('#b').fill('1000');pg.locator('#c').fill('1');pg.locator('#encode').click();pg.locator('#decode').click();assert pg.locator('#text').input_value()=='C'*128;assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth')
  pg.locator('#a').fill('2');pg.locator('#b').fill('3');pg.locator('#c').fill('5');pg.locator('#text').fill('ABAC');pg.locator('#encode').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
