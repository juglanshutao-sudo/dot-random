from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050},accept_downloads=True);e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert '稳定' in pg.locator('#status').inner_text();assert pg.locator('#profile polyline').count()==2
 pg.get_by_role('button',name='格点精确 1').click();assert float(pg.locator('#stats b').nth(2).inner_text())==1
 pg.get_by_role('button',name='失稳 1.1').click();assert '失稳' in pg.locator('#status').inner_text()
 pg.locator('#pos').fill('0');assert 'RMSE=0' in pg.locator('#at').inner_text()
 with pg.expect_download() as d:pg.locator('#download').click()
 assert Path(d.value.path()).read_text().startswith('step,t,x,u,exact')
 pg.locator('#N').fill('');pg.locator('#run').click();assert pg.locator('#download').is_disabled()
 pg.locator('#N').fill('32');pg.get_by_role('button',name='色散 .5').click();assert not pg.locator('#download').is_disabled()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline stable/unstable, exact CFL1, cursor, CSV, invalidation, 390px');b.close()
