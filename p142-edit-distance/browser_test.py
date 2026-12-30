import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '精确距离 3' in pg.locator('#fullinfo').inner_text()
  pg.locator('#k').fill('2');pg.locator('#run').click();assert '阈值结果 >2' in pg.locator('#bandinfo').inner_text()
  pg.locator('#a').fill('');pg.locator('#b').fill('🐦🐦🐦');pg.locator('#run').click();assert '计算 0 格' in pg.locator('#bandinfo').inner_text()
  pg.locator('#k').fill('');pg.locator('#run').click();assert '请输入' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('kitten');pg.locator('#b').fill('sitting');pg.locator('#k').fill('3');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
