import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '最小费用 6' in pg.locator('#result').inner_text();assert '反向 -1' in pg.locator('#trace').inner_text()
  pg.locator('#target').fill('3');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#table').inner_text()==''
  pg.locator('#go').click();assert '已发送 2/3' in pg.locator('#result').inner_text() and '目标不可满足' in pg.locator('#result').inner_text()
  pg.locator('#edges').fill('2>1:1,0');pg.locator('#go').click();assert 'u<v' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('8');pg.locator('#target').fill('20');pg.locator('#edges').fill('\n'.join(f'{i}>{j}:9,30' for i in range(1,8) for j in range(i+1,9)));pg.locator('#go').click();assert '已发送 20/20' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#n').fill('6');pg.locator('#target').fill('2');pg.locator('#edges').fill('1>2:1,0\n1>3:1,0\n2>4:1,1\n2>5:1,3\n3>4:1,3\n3>5:1,20\n4>6:1,0\n5>6:1,0');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
