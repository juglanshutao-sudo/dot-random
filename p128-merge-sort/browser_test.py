import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('#data').fill('2:1,1:2,2:1,1:1');pg.locator('#run').click();assert '总严格逆序：4' in pg.locator('#result').inner_text()
  assert pg.locator('#sorted small').all_inner_texts()==['#3','#1','#0','#2']
  pg.locator('#next').click();assert '新增跨段逆序 1' in pg.locator('#stage').inner_text()
  pg.locator('#step').fill('3');assert '累计逆序 4' in pg.locator('#stats').inner_text()
  pg.locator('#data').fill('1:2,,3:1');pg.locator('#run').click();assert '格式' in pg.locator('#err').inner_text()
  pg.locator('#data').fill('2:1, 1:2, 2:1, 1:1, 3:1, 0:3, 1:1, 2:0');pg.locator('#run').click();pg.locator('#step').fill('7')
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
