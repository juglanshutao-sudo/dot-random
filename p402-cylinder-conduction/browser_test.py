from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  pg.locator('#Ti').fill('20');assert pg.locator('#table tr').count()==0;pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(1).inner_text())==0
  pg.locator('#r0').fill('100');pg.locator('#d1').fill('1e-6');pg.locator('#d2').fill('1e-6');pg.locator('#d3').fill('1e-6');pg.locator('#Ti').fill('.1');pg.locator('#To').fill('.10000000000000002');pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(1).inner_text())<0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for id in ['section','chart']:assert pg.locator('#'+id+' text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=x.ownerSVGElement.viewBox.baseVal.height})')
  pg.locator('#d1').fill('0');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#r0').fill('.001');pg.locator('#L').fill('.001')
  for n in ['d1','d2','d3']:pg.locator('#'+n).fill('100')
  for n in ['k1','k2','k3']:pg.locator('#'+n).fill('.001')
  for aa,bb,direction in [('5e-324','0','向外'),('0','5e-324','向内')]:
   pg.locator('#Ti').fill(aa);pg.locator('#To').fill(bb);pg.locator('#solve').click()
   assert direction in pg.locator('#status').inner_text() and '下溢' in pg.locator('#status').inner_text()
   assert '下溢' in pg.locator('#stats b').nth(1).inner_text()
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 isothermal, thin layer, adjacent temperatures, invalid and stale clear');b.close()
