import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '重链和 25 · 朴素核对 25' in pg.locator('#result').inner_text()
  pg.locator('#update').click();assert '节点已更新' in pg.locator('#result').inner_text();pg.locator('#go').click();assert '重链和 37' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('-1 1\n0 2');assert '树输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#chips').inner_html()=='' and pg.locator('#go').is_disabled()
  pg.locator('#init').click();pg.locator('#u').fill('0');pg.locator('#v').fill('1');pg.locator('#go').click();assert '重链和 3' in pg.locator('#result').inner_text()
  pg.locator('#u').fill('2');pg.locator('#go').click();assert '越界' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('-1 1\n2 2\n1 3');pg.locator('#init').click();assert '环' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('-1 1000000\n'+'\n'.join(f'{i-1} 1000000' for i in range(1,40)));pg.locator('#init').click();pg.locator('#u').fill('0');pg.locator('#v').fill('39');pg.locator('#go').click();assert '重链和 40000000' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('-1 5\n0 3\n0 8\n1 -2\n1 6\n2 4\n3 7');pg.locator('#init').click();pg.locator('#u').fill('6');pg.locator('#v').fill('5');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
