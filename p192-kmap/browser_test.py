import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '全部符合：是' in pg.locator('#check').inner_text()
  pg.locator('#empty').click();assert 'F = 0' in pg.locator('#result').inner_text()
  pg.locator('#cell0').click();assert '积项数 1' in pg.locator('#result').inner_text();pg.locator('#cell0').click();assert 'F = 0' in pg.locator('#result').inner_text()
  pg.locator('#ones').click();assert 'F = 1' in pg.locator('#result').inner_text()
  pg.locator('#allx').click();assert 'F = 0' in pg.locator('#result').inner_text();pg.locator('#example').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
