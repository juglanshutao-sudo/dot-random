from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert '下限饱和' in pg.locator('#status').inner_text();assert float(pg.locator('#stats b').nth(1).inner_text())==-5
 pg.locator('#mode').select_option('non');pg.locator('#solve').click();assert '上限饱和' in pg.locator('#status').inner_text();assert float(pg.locator('#stats b').nth(1).inner_text())==5
 pg.get_by_role('button',name='小信号').click();assert '线性' in pg.locator('#status').inner_text();assert float(pg.locator('#stats b').nth(1).inner_text())==3
 pg.get_by_role('button',name='零幅值').click();assert float(pg.locator('#stats b').nth(1).inner_text())==0
 pg.locator('#Ri').fill('');pg.locator('#solve').click();assert pg.locator('#phase').is_disabled()
 pg.locator('#Ri').fill('10');pg.get_by_role('button',name='限幅例').click();assert not pg.locator('#phase').is_disabled()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline feedback modes, rail clipping, linear, zero amplitude, invalidation, 390px');b.close()
