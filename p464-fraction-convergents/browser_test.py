import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '-355/113' in pg.locator('#result').inner_text()
  pg.locator('#coeff').fill('1,1');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#table').inner_text()==''
  pg.locator('#back').click();assert '2/1' in pg.locator('#result').inner_text();assert pg.locator('#coeff').input_value()=='2'
  pg.locator('#den').fill('0');pg.locator('#go').click();assert '分母不得为0' in pg.locator('#err').inner_text()
  pg.locator('#num').fill('9'*60);pg.locator('#den').fill('1'+'0'*59);pg.locator('#go').click();assert '重建完全一致' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#num').fill('-355');pg.locator('#den').fill('113');pg.locator('#go').click();pg.locator('#table tbody tr').first.click();assert '第 0 步' in pg.locator('#focus').inner_text();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
