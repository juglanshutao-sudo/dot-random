import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert 'LCIS 长度 3 · 见证 3, 9, 10' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('1 1 1');pg.locator('#b').fill('1 1');assert '输入已变更' in pg.locator('#result').inner_text();assert not pg.locator('#table').inner_text();pg.locator('#go').click();assert 'LCIS 长度 1' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('');pg.locator('#go').click();assert 'LCIS 长度 0' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('1 '*81);pg.locator('#go').click();assert '80' in pg.locator('#err').inner_text()
  seq=' '.join(map(str,range(-40,40)));pg.locator('#a').fill(seq);pg.locator('#b').fill(seq);pg.locator('#go').click();assert 'LCIS 长度 80' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('3 4 9 1 10');pg.locator('#b').fill('5 3 8 9 10 2 1');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
