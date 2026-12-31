import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最小总权 8 · 选边 3' in pg.locator('#result').inner_text();assert pg.locator('#table tbody tr').count()>=2
  pg.locator('#n').fill('3');pg.locator('#a').fill('0 1 -4\n1 2 -3\n0 2 5');assert '输入已变更' in pg.locator('#result').inner_text();assert not pg.locator('#table').inner_text();pg.locator('#go').click();assert '最小总权 -7' in pg.locator('#result').inner_text()
  pg.locator('#root').fill('2');pg.locator('#go').click();assert '无根树形图' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0 9 1');pg.locator('#go').click();assert pg.locator('#err').inner_text()
  pg.locator('#n').fill('4');pg.locator('#root').fill('0');pg.locator('#a').fill('0 1 5\n0 2 6\n1 2 1\n2 1 1\n1 3 4\n2 3 2\n0 3 9');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
