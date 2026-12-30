import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最短长度 4' in pg.locator('#result').inner_text();assert 'BANC' in pg.locator('#word').inner_text()
  pg.locator('#s').fill('🎄a🎄a');pg.locator('#t').fill('🎄🎄');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#chars').inner_text()==''
  pg.locator('#go').click();assert '最短长度 3' in pg.locator('#result').inner_text()
  pg.locator('#t').fill('');pg.locator('#go').click();assert '最短长度 0' in pg.locator('#result').inner_text()
  pg.locator('#t').fill('z');pg.locator('#go').click();assert '不存在覆盖窗口' in pg.locator('#result').inner_text()
  pg.locator('#s').fill('x'*1024);pg.locator('#t').fill('x'*128);pg.locator('#go').click();assert '最短长度 128' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#s').fill('ADOBECODEBANC');pg.locator('#t').fill('ABC');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
