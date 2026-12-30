from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert float(pg.locator('#stats b').first.inner_text())==15
 pg.get_by_role('button',name='纯力偶').click();assert pg.locator('#status').inner_text()=='纯力偶';assert float(pg.locator('#stats b').last.inner_text())==100
 pg.locator('#rx').fill('4');pg.locator('#solve').click();assert float(pg.locator('#stats b').last.inner_text())==100
 pg.get_by_role('button',name='平衡').click();assert pg.locator('#status').inner_text()=='平衡'
 pg.get_by_role('button',name='一般力系').click();pg.locator('#add').click();pg.locator('#solve').click();assert pg.locator('#result tr').count()==4
 pg.get_by_role('button',name='删除力 3').click();pg.locator('#solve').click();assert pg.locator('#result tr').count()==3
 pg.locator('[data-k=Fx]').first.fill('');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
 pg.get_by_role('button',name='一般力系').click();pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline general/couple/balance, reference shift, add/remove, invalidation, 390px');b.close()
