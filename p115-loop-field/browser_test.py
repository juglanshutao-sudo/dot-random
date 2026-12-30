from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert pg.locator('#profile polyline').count()==3
 pg.get_by_role('button',name='反向例').click();assert float(pg.locator('#stats b').nth(3).inner_text())==0
 pg.locator('#pos').fill('300');assert pg.locator('#stats b').last.inner_text()=='−z'
 pg.get_by_role('button',name='单环例').click();assert pg.locator('#profile polyline').count()==2;assert abs(float(pg.locator('#stats b').nth(3).inner_text())-12.5664)<.0001
 pg.locator('#R1').fill('0');pg.locator('#solve').click();assert pg.locator('#pos').is_disabled()
 pg.get_by_role('button',name='同向例').click();assert not pg.locator('#pos').is_disabled()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline two/one coils, opposite cancellation, signed field, invalidation, 390px');b.close()
