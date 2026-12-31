import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  pg=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(Path('index.html').resolve().as_uri());assert '节点 6 · 根 A' in pg.locator('#result').inner_text();assert '后序：D E B F C A' in pg.locator('#buckets').inner_text()
  pg.locator('#a').fill('A B C');pg.locator('#b').fill('C A B');assert '输入已变更' in pg.locator('#result').inner_text();assert not pg.locator('#chart').inner_html();pg.locator('#go').click();assert '矛盾' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('A A');pg.locator('#b').fill('A A');pg.locator('#go').click();assert '重复标签' in pg.locator('#err').inner_text()
  pg.locator('#a').fill('');pg.locator('#b').fill('');pg.locator('#go').click();assert '空树' in pg.locator('#result').inner_text()
  seq=' '.join('N'+str(x) for x in range(60));pg.locator('#a').fill(seq);pg.locator('#b').fill(seq);pg.locator('#go').click();assert '节点 60' in pg.locator('#result').inner_text();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#a').fill('A B D E C F');pg.locator('#b').fill('D B E A C F');pg.locator('#go').click();assert pg.locator('#chart circle').count()==6;assert not errors and pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path='evidence/'+name+'.png',full_page=True);pg.close();print(name,'PASS',flush=True)
 b.close()
