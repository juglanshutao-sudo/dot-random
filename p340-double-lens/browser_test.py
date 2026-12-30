from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  pg.locator('#f1').fill('.1');assert pg.locator('#stats b').count()==0;pg.locator('#f2').fill('.2');pg.locator('#d').fill('.3');pg.locator('#solve').click();assert '∞' in pg.locator('#stats b').first.inner_text()
  pg.locator('#d').fill('.30000000000000004');pg.locator('#solve').click();assert '∞' not in pg.locator('#stats b').first.inner_text()
  pg.locator('#f1').fill('-.01');pg.locator('#f2').fill('.01');pg.locator('#d').fill('1000');pg.locator('#s').fill('.01');pg.locator('#solve').click();assert pg.locator('#stats b').count()==3
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for id in ['parallel','object']:assert pg.locator('#'+id+' text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=230})')
  pg.locator('#f1').fill('0');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 afocal exact/near, diverging extreme, invalid, labels, stale clear, reset');b.close()
