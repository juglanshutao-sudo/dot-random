import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert pg.locator('#table tbody tr').count()==32
  pg.locator('#a').fill('0 0 0 1');pg.locator('#k').fill('1');assert '输入已变更' in pg.locator('#result').inner_text();assert not pg.locator('#table').inner_text();pg.locator('#go').click();assert pg.locator('#table tbody tr').first.locator('td').all_inner_texts()==['0','3','未留存 [0,4]','2','3']
  pg.locator('#a').fill('');pg.locator('#go').click();assert 'SS保留 0 · MG保留 0' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('32');pg.locator('#go').click();assert pg.locator('#err').inner_text()
  pg.locator('#k').fill('3');pg.locator('#a').fill('0 1 0 2 0 3 0 4 1 1 2 2 2 2 3');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
