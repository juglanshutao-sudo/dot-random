from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050},accept_downloads=True);e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert pg.locator('#graph polyline').count()==3
 pg.locator('#point').fill('30');assert pg.locator('#stats b').last.inner_text()=='是';assert float(pg.locator('#result tr').first.locator('td').nth(1).inner_text())==0
 with pg.expect_download() as d:pg.locator('#download').click()
 assert len(Path(d.value.path()).read_text().splitlines())==31
 pg.locator('#name').select_option('poly');assert pg.locator('#download').is_disabled();pg.locator('#solve').click();assert pg.locator('#result tr').count()==3
 pg.locator('#x').fill('');pg.locator('#solve').click();assert pg.locator('#download').is_disabled()
 pg.locator('#x').fill('1.2');pg.locator('#name').select_option('exp');pg.locator('#solve').click();pg.locator('#point').fill('16')
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline 3 curves, tiny step collapse, real complex detail, CSV, functions, blank invalidate, 390px');b.close()
