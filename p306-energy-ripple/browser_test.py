from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#result tr').count()==6
  pg.locator('#limit').click();assert '零速边界' in pg.locator('#status').inner_text();assert float(pg.locator('#stats b').first.inner_text())==0
  for id,v in [('I','.2'),('w0','.1'),('dE','.002')]:pg.locator('#'+id).fill(v)
  pg.locator('#solve').click();assert '零速边界' in pg.locator('#status').inner_text();assert float(pg.locator('#stats b').first.inner_text())==0
  pg.locator('#dE').fill('.0019999999999999996');pg.locator('#solve').click();assert float(pg.locator('#result tr').first.locator('td').nth(1).inner_text())==2e-19
  pg.locator('#dE').fill('.0020000000000000005');pg.locator('#solve').click();assert '无物理' in pg.locator('#status').inner_text()
  pg.locator('#reset').click()
  pg.locator('#dE').fill('20001');assert '待重算' in pg.locator('#status').inner_text();assert pg.locator('#stats b').count()==0
  pg.locator('#solve').click();assert '无物理' in pg.locator('#status').inner_text()
  for id,v in [('I','10000'),('w0','10000'),('dE','1000000000000')]:pg.locator('#'+id).fill(v)
  pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(2).inner_text())==2;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('#plot text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=260})')
  pg.locator('#I').fill('0');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 zero-speed boundary, impossible energy, extreme bounds, SVG labels, stale clear, reset');b.close()
