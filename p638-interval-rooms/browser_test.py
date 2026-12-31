import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最少房间 3 · 最大重叠下界 3' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0 2\n2 4\n2 2');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#timeline').inner_html()==''
  pg.locator('#go').click();assert '最少房间 1' in pg.locator('#result').inner_text();assert '零长度' in pg.locator('#table').inner_text()
  pg.locator('#a').fill('');pg.locator('#go').click();assert '最少房间 0' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('3 1');pg.locator('#go').click();assert '开始' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('\n'.join(['0 100']*40));pg.locator('#go').click();assert '最少房间 40' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('0 5\n2 6\n4 7\n5 8\n6 9\n7 7\n8 10');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
