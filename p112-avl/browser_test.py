import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1280,900),('mobile',390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  pg.locator('[data-preset="30,10,20"]').click();assert '旋转 2' in pg.locator('#info').inner_text()
  pg.locator('#key').fill('20');pg.locator('#add').click();assert '无变化' in pg.locator('#info').inner_text()
  pg.locator('#remove').click();assert '中序：10, 30' in pg.locator('#order').inner_text()
  pg.locator('#key').fill('');pg.locator('#add').click();assert '请输入' in pg.locator('#err').inner_text()
  pg.locator('#reset').click();assert '节点 0' in pg.locator('#info').inner_text()
  pg.locator('#deletion').click();assert '旋转 1' in pg.locator('#info').inner_text()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
