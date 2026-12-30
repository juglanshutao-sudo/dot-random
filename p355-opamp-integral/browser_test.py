from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,name in [(1440,'desktop'),(320,'mobile')]:
  pg=b.new_page(viewport={'width':w,'height':900});err=[];req=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.on('request',lambda x:req.append(x.url));pg.goto((r/'index.html').as_uri())
  pg.locator('#p').fill('0');assert pg.locator('#stats b').count()==0;pg.locator('#v0').fill('4');pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(1).inner_text())==4
  pg.locator('#mode').select_option('square');pg.locator('#p').fill('.5');pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(1).inner_text())==-1
  pg.locator('#R').fill('.01');pg.locator('#C').fill('.01');pg.locator('#f').fill('.01');pg.locator('#dc').fill('100');pg.locator('#p').fill('4');pg.locator('#solve').click();assert pg.locator('#stats b').count()==3
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for id in ['inputPlot','outPlot']:assert pg.locator('#'+id+' text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=200})')
  pg.locator('#f').fill('0');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  pg.locator('#R').fill('1');pg.locator('#C').fill('1');pg.locator('#A').fill('100');pg.locator('#f').fill('1');pg.locator('#dc').fill('0');pg.locator('#v0').fill('0');pg.locator('#mode').select_option('sine');pg.locator('#p').fill('.9999999999999999');pg.locator('#solve').click();assert abs(float(pg.locator('#stats b').first.inner_text())/(-6.283185307179586e-14)-1)<1e-7;assert abs(float(pg.locator('#stats b').nth(1).inner_text())/(-3.141592653589793e-24)-1)<1e-7
  pg.locator('#mode').select_option('square');pg.locator('#solve').click();assert abs(float(pg.locator('#stats b').nth(1).inner_text())/(-1e-8)-1)<1e-7
  pg.locator('#reset').click();pg.screenshot(path=str(r/f'evidence/{name}.png'),full_page=True);assert not err;assert all(x.startswith('file:') for x in req);pg.close()
 print('PASS offline 1440/320 initial, square jump, extreme DC, invalid and stale clear');b.close()
