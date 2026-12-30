import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '30 格与朴素一致' in pg.locator('#result').inner_text()
  pg.locator('#stage').select_option('diff');assert pg.locator('#grid .marked').count()==4;assert pg.locator('#grid .sentinel').count()==12
  pg.locator('#ops').fill('');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#grid').inner_text()==''
  pg.locator('#base').fill('-10');pg.locator('#go').click();pg.locator('#stage').select_option('final');assert pg.locator('#grid td').first.inner_text()=='-10'
  pg.locator('#ops').fill('1,1,21,2,1');pg.locator('#go').click();assert '端点合法' in pg.locator('#err').inner_text()
  pg.locator('#R').fill('20');pg.locator('#C').fill('20');pg.locator('#base').fill('1000000');pg.locator('#ops').fill('\n'.join(['1,1,20,20,1000000']*100));pg.locator('#go').click();assert '400 格与朴素一致' in pg.locator('#result').inner_text();assert pg.locator('#grid td').last.inner_text()=='101000000';assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#R').fill('5');pg.locator('#C').fill('6');pg.locator('#base').fill('0');pg.locator('#ops').fill('1,1,3,4,3\n2,3,5,6,-2\n4,2,5,5,5');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
