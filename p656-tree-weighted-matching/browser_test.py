import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最大权重 12 · 匹配边 2' in pg.locator('#result').inner_text()
  pg.locator('#m').fill('2');pg.locator('#a').fill('0 1 -5');assert '输入已变更' in pg.locator('#result').inner_text();assert not pg.locator('#table').inner_text();pg.locator('#go').click();assert '最大权重 0 · 匹配边 0' in pg.locator('#result').inner_text()
  pg.locator('#m').fill('1');pg.locator('#a').fill('');pg.locator('#go').click();assert '最大权重 0' in pg.locator('#result').inner_text()
  pg.locator('#m').fill('4');pg.locator('#a').fill('0 1 2\n1 2 2\n2 0 2');pg.locator('#go').click();assert '不连通' in pg.locator('#err').inner_text()
  pg.locator('#m').fill('5');pg.locator('#a').fill('0 1 6\n1 2 10\n2 3 6\n2 4 -2');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
