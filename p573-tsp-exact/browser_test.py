import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '独立穷举' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0 0\n3 0\n3 4\n0 4');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#graphs').inner_html()==''
  pg.locator('#go').click();assert '最优 14.0000 · 最近邻 14.0000 · 独立穷举 14.0000' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0 0\n0 0\n3 4');pg.locator('#go').click();assert '重复' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('10');pg.locator('#gen').click();assert '362880' in pg.locator('#metrics').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('0 0\n3 0\n3 4\n0 4\n2 1\n1 2');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
