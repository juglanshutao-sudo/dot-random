import math,os
from pathlib import Path
from playwright.sync_api import sync_playwright
r=(Path(__file__).resolve().parents[4]/'p164-bernoulli-head')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];requests=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda e:requests.append(e.url));pg.goto((r/'index.html').as_uri())
  vals=[float(pg.locator('#result tr').nth(i).locator('td').nth(1).inner_text()) for i in range(3)]
  assert abs(vals[1]/vals[0]-4)<1e-4 and vals[0]==vals[2]
  pg.get_by_role('button',name='静液').click();pg.locator('#pos').fill('100');P=float(pg.locator('#point b').nth(3).inner_text());assert abs(P-(150-19.62))<1e-3
  pg.locator('#Q').fill('0');pg.locator('#z2').fill('-2');pg.locator('#z3').fill('1');assert pg.locator('#result tr').count()==0 and pg.locator('#pos').is_disabled();pg.locator('#solve').click();pg.locator('#pos').fill('150');P=float(pg.locator('#point b').nth(3).inner_text());assert abs(P-(150+4.905))<.001
  pg.locator('#D2').fill('');pg.locator('#solve').click();assert pg.locator('#pos').is_disabled() and pg.locator('#result tr').count()==0
  pg.get_by_role('button',name='水平缩扩').click();pg.locator('#Q').fill('50');pg.locator('#D2').fill('.02');pg.locator('#solve').click();assert '绝压≤0' in pg.locator('#status').inner_text()
  pg.locator('#pos').fill('100');assert float(pg.locator('#point b').nth(3).inner_text())<0
  pg.get_by_role('button',name='抬高').click();pg.locator('#pos').fill('37');assert pg.locator('#head polyline').count()==3
  assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth') and not errors and all(x.startswith(('file:','data:','blob:')) for x in requests)
  pg.screenshot(path=f'P164-{w}.png',full_page=True);print(w,'PASS');pg.close()
 b.close()
