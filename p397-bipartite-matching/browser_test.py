import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '覆盖检查 通过' in pg.locator('#cover').inner_text()
  pg.locator('#p').fill('0');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert 'DFS匹配 0；HK匹配 0' in pg.locator('#result').inner_text()
  pg.locator('#p').fill('1');pg.locator('#l').fill('80');pg.locator('#r').fill('80');pg.locator('#run').click();assert 'DFS匹配 80；HK匹配 80' in pg.locator('#result').inner_text()
  pg.locator('#l').fill('0');pg.locator('#run').click();assert '顶点' in pg.locator('#err').inner_text()
  pg.locator('#l').fill('12');pg.locator('#r').fill('12');pg.locator('#p').fill('.25');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
