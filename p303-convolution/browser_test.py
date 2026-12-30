import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '输出长 6；FFT填充 8' in pg.locator('#result').inner_text()
  pg.locator('#x').fill('1,2,3');pg.locator('#h').fill('1');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '输出长 3；FFT填充 4' in pg.locator('#result').inner_text()
  pg.locator('#x').fill('1,,2');pg.locator('#run').click();assert '十进制' in pg.locator('#err').inner_text()
  pg.locator('#x').fill('1,2,3,4');pg.locator('#h').fill('1,-1,2');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
