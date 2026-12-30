from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '长度 4' in pg.locator('#result').inner_text()
  pg.locator('#pick').select_option(index=1);assert '深度 1' in pg.locator('#detail').inner_text()
  pg.locator('#a').fill('🎄字');pg.locator('#b').fill('字🎄');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#alignment').inner_text()==''
  pg.locator('#go').click();assert '长度 1' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('a'*201);pg.locator('#go').click();assert '最多200' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('字'*200);pg.locator('#b').fill('字'*200);pg.locator('#go').click();assert '长度 200' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('ABCBDAB');pg.locator('#b').fill('BDCABA');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
