import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert pg.locator('#table tr').count()==201
  pg.locator('#n').fill('1');assert pg.locator('#result').inner_text()=='';pg.locator('#go').click();assert 'BST 200 次比较 · Splay 200 次比较 · 0 次旋转' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('');pg.locator('#go').click();assert '不能为空' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('100');pg.locator('#m').fill('1000');pg.locator('#go').click();assert pg.locator('#table tr').count()==1001
  pg.locator('#n').fill('30');pg.locator('#m').fill('200');pg.locator('#go').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
