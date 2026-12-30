import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert 'FFD 3 箱 · 最优 2 箱 · 穷举 2' in pg.locator('#result').inner_text()
  pg.locator('#ffExample').click();assert 'FF 3 箱 · FFD 2 箱 · 最优 2' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('11');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#boxes').inner_html()==''
  pg.locator('#go').click();assert '容量' in pg.locator('#err').inner_text()
  pg.locator('#a').fill(','.join(['10']*12));pg.locator('#go').click();assert '最优 12 箱' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#ffdExample').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
