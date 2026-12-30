import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '最短距离 3' in pg.locator('#result').inner_text()
  pg.locator('#cycle').click();assert '无有限最短路' in pg.locator('#result').inner_text() and pg.locator('.bad').count()>0
  pg.locator('#from').fill('4');pg.locator('#to').fill('4');pg.locator('#query').click();assert '最短距离 0' in pg.locator('#result').inner_text()
  pg.locator('#step').fill('0');assert '初始化' in pg.locator('#stage').inner_text() and pg.locator('.bad').count()==0
  pg.locator('#edges').fill('0>9:1');pg.locator('#run').click();assert '非法' in pg.locator('#err').inner_text();pg.locator('#normal').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
