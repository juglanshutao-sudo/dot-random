from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050},accept_downloads=True);e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert pg.locator('#profile polyline').count()==3
 pg.get_by_role('button',name='CFL 1').click();assert float(pg.locator('#metrics tr').first.locator('td').nth(1).inner_text())<1e-10
 pg.get_by_role('button',name='失稳 1.1').click();assert '失稳' in pg.locator('#status').inner_text()
 pg.locator('#pos').fill('0');assert float(pg.locator('#metrics tr').first.locator('td').nth(1).inner_text())==0
 with pg.expect_download() as d:pg.locator('#download').click()
 assert Path(d.value.path()).read_text().startswith('t,x,upwind,LW,reference')
 pg.locator('#shape').select_option('gauss');assert pg.locator('#download').is_disabled()
 pg.get_by_role('button',name='CFL .5').click();assert pg.locator('#profile polyline').count()==3
 pg.locator('#N').fill('');pg.locator('#run').click();assert pg.locator('#download').is_disabled()
 pg.locator('#N').fill('64');pg.locator('#shape').select_option('square');pg.locator('#run').click()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline CFL1/unstable, both inputs, cursor, CSV, invalidation, 390px');b.close()
