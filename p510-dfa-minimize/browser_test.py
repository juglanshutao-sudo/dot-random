import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '可达 4 · 最小 3' in pg.locator('#result').inner_text()
  pg.locator('#final').fill('');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#table').inner_text()==''
  pg.locator('#go').click();assert '最小 1 状态' in pg.locator('#result').inner_text()
  pg.locator('#rows').fill('12,0');pg.locator('#go').click();assert '后继' in pg.locator('#err').inner_text()
  pg.locator('#rows').fill('\n'.join(f'{(i+1)%12},{i}' for i in range(12)));pg.locator('#final').fill('0');pg.locator('#go').click();assert '最小 12 状态' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#rows').fill('1,2\n1,3\n2,2\n1,3\n4,4');pg.locator('#final').fill('1,3');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
