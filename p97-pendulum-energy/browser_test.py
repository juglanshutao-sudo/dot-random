from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050},accept_downloads=True);e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert pg.locator('#angles polyline').count()==3
 pg.get_by_role('button',name='小角5°').click();assert pg.locator('#angles polyline').count()==4
 pg.locator('#pos').fill('0');assert float(pg.locator('#stats b').first.inner_text())==0
 with pg.expect_download() as d:pg.locator('#download').click()
 assert len(Path(d.value.path()).read_text().splitlines())==2404
 pg.locator('#angle').fill('0');pg.locator('#run').click();assert '未定义' in pg.locator('#result').inner_text()
 pg.locator('#dt').fill('');pg.locator('#run').click();assert pg.locator('#download').is_disabled()
 pg.locator('#dt').fill('.1');pg.locator('#angle').fill('45');pg.locator('#run').click();assert not pg.locator('#download').is_disabled()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline methods, small angle, cursor, CSV, zero-energy, blank invalidate, 390px');b.close()
