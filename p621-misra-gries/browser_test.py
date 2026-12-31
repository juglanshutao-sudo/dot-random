import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '二遍确定高频 0' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('0,1,2,0,1,2');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#table').inner_html()==''
  pg.locator('#go').click();assert '候选 0 · 二遍确定高频 无 · 遗漏标签 3' in pg.locator('#result').inner_text()
  pg.locator('#k').fill('0');pg.locator('#go').click();assert '1–12' in pg.locator('#err').inner_text()
  pg.locator('#k').fill('12');pg.locator('#n').fill('300');pg.locator('#gen').click();assert '候选' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#k').fill('2');pg.locator('#a').fill('0,1,2,0,0,1,3,0,1,0,2,0');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
