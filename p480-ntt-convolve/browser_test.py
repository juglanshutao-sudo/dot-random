import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '6 个系数' in pg.locator('#result').inner_text()
  pg.locator('#which').select_option('C');assert '乘 N⁻¹' in pg.locator('#stageinfo').inner_text();pg.locator('#stage').select_option('0');assert '输入' in pg.locator('#stageinfo').inner_text()
  pg.locator('#a').fill('-1');pg.locator('#b').fill('2');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#output').inner_text()==''
  pg.locator('#go').click();assert '65535' in pg.locator('#output').inner_text()
  pg.locator('#a').fill('1000001');pg.locator('#go').click();assert '整数系数' in pg.locator('#err').inner_text()
  pg.locator('#a').fill(','.join(['1000000']*128));pg.locator('#b').fill(','.join(['-1000000']*128));pg.locator('#go').click();assert '255 个系数' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('1,2,3,4');pg.locator('#b').fill('5,-1,2');pg.locator('#which').select_option('A');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
