from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert float(pg.locator('#stats b').nth(1).inner_text())==50;assert pg.locator('#circuit path[marker-end]').count()==2
 pg.get_by_role('button',name='容性').click();assert float(pg.locator('#checks b').nth(1).inner_text())<0
 pg.get_by_role('button',name='升压').click();assert float(pg.locator('#stats b').nth(1).inner_text())==200
 pg.locator('#mode').select_option('open');pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(2).inner_text())==0
 pg.locator('#V').fill('0');pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(1).inner_text())==0
 pg.locator('#N1').fill('');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
 pg.get_by_role('button',name='感性').click()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline step-up/down, capacitive, open/zero, invalidation, 390px');b.close()
