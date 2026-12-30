import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最后标签 4 · 独立模拟 一致' in pg.locator('#result').inner_text();assert '3 → 6 → 2 → 7 → 5 → 1 → 4' in pg.locator('#order').inner_text()
  pg.locator('#prev').click();assert pg.locator('#label').inner_text()=='6 / 7'
  pg.locator('#k').fill('1');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#tokens').inner_html()==''
  pg.locator('#go').click();assert '最后标签 7' in pg.locator('#result').inner_text()
  pg.locator('#k').fill('0');pg.locator('#go').click();assert '正整数' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('150');pg.locator('#k').fill('9'*30);pg.locator('#go').click();assert '一致' in pg.locator('#result').inner_text();assert pg.locator('#tokens .token').count()==150;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('7');pg.locator('#k').fill('3');pg.locator('#go').click();pg.locator('#prev').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
