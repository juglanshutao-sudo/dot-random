import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '同构：结构相同' in pg.locator('#result').inner_text()
  pg.locator('#b').fill('0 1\n0 2\n0 3\n0 4');assert '输入已变更' in pg.locator('#result').inner_text();assert not pg.locator('#table').inner_text();pg.locator('#go').click();assert '不同构' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('1');pg.locator('#m').fill('1');pg.locator('#a').fill('');pg.locator('#b').fill('');pg.locator('#go').click();assert '同构：结构相同' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('4');pg.locator('#a').fill('0 1\n1 2\n2 0');pg.locator('#go').click();assert '不连通' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('60');pg.locator('#m').fill('60');q='\n'.join(f'{i} {i+1}' for i in range(59));pg.locator('#a').fill(q);pg.locator('#b').fill(q);pg.locator('#go').click();assert '同构：结构相同' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('5');pg.locator('#m').fill('5');pg.locator('#a').fill('0 1\n1 2\n1 3\n3 4');pg.locator('#b').fill('4 2\n2 0\n2 3\n3 1');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
