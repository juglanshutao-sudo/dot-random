import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '两法稳定顺序 一致' in pg.locator('#result').inner_text()
  assert pg.locator('#out .chip small').all_inner_texts()==['#1','#4','#3','#5','#0','#2','#6']
  pg.locator('#a').fill('');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#out').inner_html()==''
  pg.locator('#go').click();assert '记录 0 项' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('51');pg.locator('#go').click();assert '−50至50' in pg.locator('#err').inner_text()
  pg.locator('#a').fill(','.join(['50','-50']*40));pg.locator('#go').click();assert '键范围 101' in pg.locator('#result').inner_text();assert pg.locator('#out .chip').count()==80;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('3,-2,3,0,-2,1,3');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
