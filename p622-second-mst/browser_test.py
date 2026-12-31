import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert 'MST 3 · 不同树 3 · 严格次优 4' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0 1 1\n1 2 1\n0 2 1');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#table').inner_html()==''
  pg.locator('#go').click();assert 'MST 2 · 不同树 2 · 严格次优 不存在' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0 1 -1\n1 2 0');pg.locator('#go').click();assert 'MST -1 · 不同树 不存在' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0 1 2');pg.locator('#go').click();assert '连通' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('8');pg.locator('#gen').click();assert '核对 一致' in pg.locator('#check').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('3');pg.locator('#a').fill('0 1 1\n1 2 2\n0 2 2');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
