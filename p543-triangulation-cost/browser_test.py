import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最优' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0 0\n3 0\n3 4\n0 4');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#graphs').inner_html()==''
  pg.locator('#go').click();assert '最优 5.0000 · 贪心 5.0000' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0 0\n3 0\n1 0');pg.locator('#go').click();assert '严格凸' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('10');pg.locator('#gen').click();assert '最优' in pg.locator('#result').inner_text();assert pg.locator('#graphs svg').count()==2;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('0 0\n5 0\n7 3\n5 7\n0 6\n-2 3');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
