import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert 'ax+by=2' in pg.locator('#verify').inner_text()
  pg.locator('#a').fill('');assert pg.locator('#result').inner_text()=='';pg.locator('#go').click();assert '整数' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('0');pg.locator('#b').fill('0');pg.locator('#c').fill('0');pg.locator('#go').click();assert '所有整数' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('9'*30);pg.locator('#b').fill('9'*29+'8');pg.locator('#c').fill('9'*30);pg.locator('#t').fill('9'*30);pg.locator('#go').click();assert 'ax+by='+'9'*30 in pg.locator('#verify').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('4');pg.locator('#b').fill('6');pg.locator('#c').fill('2');pg.locator('#t').fill('3');pg.locator('#go').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
