import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#w').fill('4');pg.locator('#h').fill('3');pg.locator('#p').fill('0');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert pg.locator('#result').inner_text()=='单向 5；双向 5'
  pg.locator('#p').fill('1');pg.locator('#run').click();assert pg.locator('#result').inner_text()=='单向 不可达；双向 不可达'
  pg.locator('#w').fill('0');pg.locator('#run').click();assert '宽高' in pg.locator('#err').inner_text()
  pg.locator('#w').fill('70');pg.locator('#h').fill('70');pg.locator('#p').fill('0');pg.locator('#run').click();assert '双向 138' in pg.locator('#result').inner_text()
  pg.locator('#w').fill('24');pg.locator('#h').fill('24');pg.locator('#p').fill('.15');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
