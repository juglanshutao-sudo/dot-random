import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '整数根 9999999999999 · 牛顿 一致' in pg.locator('#result').inner_text()
  pg.locator('#example').click();assert '整数根 1234567890123456789' in pg.locator('#result').inner_text();pg.locator('#mode').select_option('newton');assert '下一估计' in pg.locator('#table').inner_text()
  pg.locator('#a').fill('0');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#table').inner_html()==''
  pg.locator('#go').click();assert '整数根 0' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('-1');pg.locator('#go').click();assert '非负' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('9'*120);pg.locator('#go').click();assert '整数根 '+'9'*60 in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('99999999999999999999999999');pg.locator('#mode').select_option('bit');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
