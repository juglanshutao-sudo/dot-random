import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert 'μ=2；λ=3' in pg.locator('#result').inner_text();pg.locator('#next').click();assert '追赶' in pg.locator('#event').inner_text()
  pg.locator('#start').fill('5');pg.locator('#run').click();assert 'μ=0；λ=1' in pg.locator('#result').inner_text()
  pg.locator('#f').fill('9');pg.locator('#run').click();assert '有效' in pg.locator('#err').inner_text()
  pg.locator('#f').fill('1,2,3,4,2,5');pg.locator('#start').fill('0');pg.locator('#run').click();pg.locator('#step').fill(pg.locator('#step').get_attribute('max'));assert 'λ计数 3' in pg.locator('#detail').inner_text()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
