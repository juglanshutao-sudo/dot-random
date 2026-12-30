import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最优总分 -2' in pg.locator('#result').inner_text()
  pg.locator('#a').fill('AAAA');pg.locator('#b').fill('');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#align').inner_html()==''
  pg.locator('#go').click();assert '最优总分 -6 · 4 列' in pg.locator('#result').inner_text();pg.locator('#state').select_option('1');assert '-6' in pg.locator('#table').inner_text()
  pg.locator('#a').fill('A-');pg.locator('#go').click();assert '大写' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('A'*40);pg.locator('#b').fill('A'*40);pg.locator('#go').click();assert '最优总分 80' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('ABBBBA');pg.locator('#b').fill('AA');pg.locator('#state').select_option('0');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
