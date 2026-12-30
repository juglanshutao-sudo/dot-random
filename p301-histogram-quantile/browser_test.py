import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri())
  assert '排序保留 512 样本槽；摘要 16' in pg.locator('#result').inner_text()
  pg.locator('#b').fill('1');assert pg.locator('#result').inner_text()=='';pg.locator('#run').click();assert '0.500000' in pg.locator('#table').inner_text()
  pg.locator('#b').fill('0');pg.locator('#run').click();assert '桶数' in pg.locator('#err').inner_text()
  pg.locator('#b').fill('256');pg.locator('#n').fill('20000');pg.locator('#type').select_option('boundary');pg.locator('#run').click();assert '20000' in pg.locator('#result').inner_text()
  pg.locator('#n').fill('512');pg.locator('#b').fill('16');pg.locator('#type').select_option('multi');pg.locator('#run').click()
  assert not errors and pg.evaluate('document.documentElement.scrollWidth <= innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS')
 b.close()
