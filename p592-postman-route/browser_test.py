import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最小闭环 16 · 原边总权 15 · 重复成本 1' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('3');pg.locator('#a').fill('0 1 2\n1 2 3');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#route').inner_text()==''
  pg.locator('#go').click();assert '最小闭环 10' in pg.locator('#result').inner_text();assert pg.locator('#route').inner_text()=='0 → 1 → 2 → 1 → 0'
  pg.locator('#a').fill('0 1 2');pg.locator('#go').click();assert '连通' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('8');pg.locator('#gen').click();assert '最小闭环' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('4');pg.locator('#a').fill('0 1 2\n1 2 3\n2 3 4\n3 0 5\n0 2 1');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
