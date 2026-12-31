import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '密集精确核对 一致' in pg.locator('#result').inner_text();assert '66049' in pg.locator('#metrics').inner_text()
  pg.locator('#example').click();assert '乘积非零 2 项' in pg.locator('#result').inner_text();assert pg.locator('#table tbody tr').last.locator('td').all_inner_texts()==['2','-1','-1']
  pg.locator('#a').fill('0 5\n0 -5');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#table').inner_html()==''
  pg.locator('#go').click();assert '乘积非零 0 项' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('257 1');pg.locator('#go').click();assert '指数' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('256 '+'9'*30);pg.locator('#b').fill('256 '+'9'*30);pg.locator('#go').click();assert '512' in pg.locator('#table').inner_text();assert str(int('9'*30)**2) in pg.locator('#table').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('0 1\n100 3\n256 -2');pg.locator('#b').fill('0 2\n100 -6\n256 4');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
