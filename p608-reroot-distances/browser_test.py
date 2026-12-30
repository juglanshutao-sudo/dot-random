import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最小距离和 6 · 节点 2 · BFS 一致' in pg.locator('#result').inner_text()
  pg.locator('#root').fill('5');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#table').inner_html()==''
  pg.locator('#go').click();assert '最小距离和 6 · 节点 2' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('4');pg.locator('#root').fill('0');pg.locator('#a').fill('0 1\n1 2\n2 3');pg.locator('#go').click();assert '最小距离和 4 · 节点 1, 2' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0 1\n1 2\n2 0');pg.locator('#go').click();assert '成环' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('1');pg.locator('#a').fill('');pg.locator('#go').click();assert '最小距离和 0 · 节点 0' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('40');pg.locator('#gen').click();assert 'BFS 一致' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('6');pg.locator('#a').fill('0 1\n0 2\n2 3\n2 4\n2 5');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
