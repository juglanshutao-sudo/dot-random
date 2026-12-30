import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最少 2 条路径' in pg.locator('#result').inner_text()
  pg.locator('#edges').fill('1>2,2>1');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#paths').inner_text()==''
  pg.locator('#go').click();assert '有向环' in pg.locator('#err').inner_text()
  pg.locator('#edges').fill('');pg.locator('#go').click();assert '最少 6 条路径' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('12');pg.locator('#edges').fill(','.join(f'{u}>{v}' for u in range(1,13) for v in range(u+1,13)));pg.locator('#go').click();assert '最少 1 条路径' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('6');pg.locator('#edges').fill('1>3, 1>4, 2>3, 3>5, 4>5, 4>6');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
