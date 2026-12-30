from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '合法顺序 5 条' in pg.locator('#result').inner_text()
  pg.locator('#edges').fill('1>2,2>1');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#order').inner_text()==''
  pg.locator('#go').click();assert '合法顺序 0 条' in pg.locator('#result').inner_text();assert '存在环' in pg.locator('#rankerr').inner_text()
  pg.locator('#edges').fill('');pg.locator('#n').fill('18');pg.locator('#go').click();assert '6402373705728000' in pg.locator('#result').inner_text()
  pg.locator('#rank').fill('6402373705728000');pg.locator('#select').click();assert pg.locator('#order .chip').first.inner_text()=='18'
  pg.locator('#rank').fill('6402373705728001');assert pg.locator('#order').inner_text()=='';pg.locator('#select').click();assert '序号必须' in pg.locator('#rankerr').inner_text()
  pg.locator('#n').fill('5');pg.locator('#edges').fill('1>3, 2>3, 2>4, 3>5, 4>5');pg.locator('#rank').fill('1');pg.locator('#go').click()
  assert pg.locator('#graph').evaluate('(e)=>e.scrollHeight<=e.clientHeight+1');assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
