from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert 'CCM' in pg.locator('#status').inner_text();assert pg.locator('#indI polyline').count()==1
 pg.locator('#phase').fill('750');assert pg.locator('#stats b').last.inner_text()=='OFF'
 pg.get_by_role('button',name='临界例').click();assert 'BCM' in pg.locator('#status').inner_text()
 pg.get_by_role('button',name='轻载例').click();assert pg.locator('#phase').is_disabled();assert pg.locator('#indI polyline').count()==0
 pg.get_by_role('button',name='CCM例').click();pg.locator('#D').fill('');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
 pg.get_by_role('button',name='CCM例').click();pg.locator('#phase').fill('250');assert pg.locator('#stats b').last.inner_text()=='ON'
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline CCM/BCM/DCM, ON/OFF, stale invalidation, invalid D, 390px');b.close()
