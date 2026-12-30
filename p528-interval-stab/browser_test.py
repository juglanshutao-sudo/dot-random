import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最少 3 个点' in pg.locator('#result').inner_text()
  pg.locator('#intervals').fill('1,2\n2,3');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#points').inner_text()==''
  pg.locator('#go').click();assert '最少 1 个点' in pg.locator('#result').inner_text();assert pg.locator('#points').inner_text()=='2'
  pg.locator('#intervals').fill('');pg.locator('#go').click();assert '最少 0 个点' in pg.locator('#result').inner_text()
  pg.locator('#intervals').fill('2,1');pg.locator('#go').click();assert '左端≤右端' in pg.locator('#err').inner_text()
  pg.locator('#intervals').fill('\n'.join(f'{i*2},{i*2+1}' for i in range(16)));pg.locator('#go').click();assert '最少 16 个点' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#intervals').fill('1,4\n2,6\n4,7\n8,10\n9,11\n-3,0');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
