import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '逐格标签 一致' in pg.locator('#result').inner_text()
  pg.locator('#type').select_option('checker');pg.locator('#w').fill('2');pg.locator('#h').fill('2');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert 'BFS 2 组' in pg.locator('#result').inner_text()
  pg.locator('#mode').select_option('8');pg.locator('#run').click();assert 'BFS 1 组' in pg.locator('#result').inner_text()
  pg.locator('#w').fill('0');pg.locator('#run').click();assert '宽高' in pg.locator('#err').inner_text()
  pg.locator('#w').fill('80');pg.locator('#h').fill('80');pg.locator('#run').click();assert '逐格标签 一致' in pg.locator('#result').inner_text()
  pg.locator('#w').fill('24');pg.locator('#h').fill('24');pg.locator('#type').select_option('clusters');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
