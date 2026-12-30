import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert 'p(7) = 15' in pg.locator('#total').inner_text();assert '序号 5' in pg.locator('#result').inner_text()
  pg.locator('#parts').fill('4,2,1');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#partsOut').inner_text()==''
  pg.locator('#rank').click();assert '4 + 2 + 1' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('0');pg.locator('#query').fill('1');pg.locator('#unrank').click();assert '空分拆' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('500');pg.locator('#count').click();total=pg.locator('#total').inner_text().split(' = ')[1];assert int(total)>2**53;pg.locator('#query').fill(total);pg.locator('#unrank').click();assert '双向核对一致' in pg.locator('#result').inner_text();assert pg.locator('#parts').input_value()=='500';assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#query').fill(str(int(total)+1));pg.locator('#unrank').click();assert '序号必须' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('7');pg.locator('#query').fill('5');pg.locator('#unrank').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
