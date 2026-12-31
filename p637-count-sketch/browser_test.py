import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert 'MAE' in pg.locator('#result').inner_text();assert pg.locator('#table tbody tr').count()==32
  pg.locator('#a').fill('0 5\n0 -8');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#table').inner_html()==''
  pg.locator('#go').click();cells=pg.locator('#table tbody tr').first.locator('td').all_inner_texts();assert cells[1]=='-3' and cells[3]=='-3'
  pg.locator('#a').fill('');pg.locator('#go').click();assert 'MAE 0.000 · 最大绝对误差 0 · 精确 32/32' in pg.locator('#result').inner_text()
  pg.locator('#w').fill('1');pg.locator('#go').click();assert '桶宽' in pg.locator('#err').inner_text()
  pg.locator('#w').fill('32');pg.locator('#d').select_option('7');pg.locator('#n').fill('200');pg.locator('#gen').click();assert '1400' in pg.locator('#metrics').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#w').fill('8');pg.locator('#d').select_option('3');pg.locator('#a').fill('0 5\n1 3\n0 -8\n2 4\n1 -1\n10 7\n5 -3');pg.locator('#go').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
