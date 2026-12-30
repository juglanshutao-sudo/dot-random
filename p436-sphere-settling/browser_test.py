from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  assert pg.locator('#rows tr').count()==2
  assert 'Stokes 终端判据：处于' in pg.locator('#validity').inner_text()
  pg.locator('#fast').click();assert 'Newton 终端判据：处于' in pg.locator('#validity').inner_text()
  pg.locator('#t').fill('0');assert pg.locator('#rows tr').count()==0;pg.locator('#solve').click();assert '0.0000e+0' in pg.locator('#rows').inner_text()
  pg.locator('#rs').fill('500');pg.locator('#solve').click();assert pg.locator('#rows tr').count()==0
  pg.locator('#reset').click();assert pg.locator('#rows tr').count()==2
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert pg.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.x+b.width<=v.x+v.width&&b.y>=v.y&&b.y+b.height<=v.y+v.height})')
  pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS actual offline 1440/320, alternate input, invalid data, stale clear, reset, SVG bounds');b.close()
