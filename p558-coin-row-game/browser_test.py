import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '净优势 11' in pg.locator('#result').inner_text()
  pg.locator('#right').click();assert pg.locator('#table tbody tr').count()==2;assert pg.locator('#coins .coin').count()==2
  pg.locator('#auto').click();assert '净优势 11' in pg.locator('#hint').inner_text();assert pg.locator('#left').is_disabled()
  pg.locator('#a').fill('0');assert '输入已变更' in pg.locator('#result').inner_text();assert pg.locator('#coins').inner_html()==''
  pg.locator('#go').click();pg.locator('#left').click();assert '净优势 0' in pg.locator('#hint').inner_text()
  pg.locator('#a').fill('-1');pg.locator('#go').click();assert '整数' in pg.locator('#err').inner_text()
  pg.locator('#a').fill(','.join(['1000000']*40));pg.locator('#auto').click();assert '净优势 0' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('8,15,3,7');pg.locator('#auto').click();assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
