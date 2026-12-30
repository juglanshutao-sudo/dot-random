import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '直径 2 · 半径 1 · 起点分量双扫 1' in pg.locator('#result').inner_text()
  pg.locator('#e').fill('0 1\n1 2');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#graph').inner_html()==''
  pg.locator('#go').click();assert '全局未定义 · 2 个分量' in pg.locator('#result').inner_text();assert '∞' in pg.locator('#table').inner_text()
  pg.locator('#start').fill('4');pg.locator('#go').click();assert '超范围' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('14');pg.locator('#d').fill('100');pg.locator('#gen').click();assert '直径 1 · 半径 1' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#example').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
