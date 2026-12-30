import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最少 3 刀' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('🙂a🙂b');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#parts').inner_text()==''
  pg.locator('#go').click();assert '最少 1 刀 · 2 段 · 4 码点' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('');pg.locator('#go').click();assert '最少 0 刀 · 0 段' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('甲'*81);pg.locator('#go').click();assert '80' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('🙂'*80);pg.locator('#go').click();assert '最少 0 刀' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('abacdc🙂x🙂甲乙甲');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
