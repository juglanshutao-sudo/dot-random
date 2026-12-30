import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert pg.locator('#table .collision').count()>0
  pg.locator('#text').fill('🎄a🎄');pg.locator('#pat').fill('🎄');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#table').inner_text()==''
  pg.locator('#go').click();assert '0, 2' in pg.locator('#positions').inner_text()
  pg.locator('#pat').fill('');pg.locator('#go').click();assert '模式1–128' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('2048');pg.locator('#m').fill('128');pg.locator('#generate').click();assert '完整位置一致' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#text').fill('adadaadaad');pg.locator('#pat').fill('a');pg.locator('#q').select_option('3');pg.locator('#go').click();assert pg.locator('#table .collision').count()>0 and not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
