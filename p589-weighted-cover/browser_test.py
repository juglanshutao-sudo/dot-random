import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '贪心 12 · 最优 8 · 独立DP 8' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('2: 0 1');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#table').inner_html()==''
  pg.locator('#go').click();assert '贪心 不可行 · 最优 不可行' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0: 0');pg.locator('#go').click();assert '成本' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('10');pg.locator('#m').fill('14');pg.locator('#gen').click();assert '16384' in pg.locator('#metrics').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#example').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
