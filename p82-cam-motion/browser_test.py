from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert pg.locator('#cam polygon').count()==1;assert float(pg.locator('#stats b').nth(1).inner_text())==10
 pg.locator('#angle').fill('130');assert pg.locator('#stats b').first.inner_text()=='高休止'
 pg.locator('#angle').fill('360');assert float(pg.locator('#stats b').nth(1).inner_text())==0
 pg.locator('#mode').select_option('harmonic');assert pg.locator('#angle').is_disabled();pg.locator('#solve').click()
 pg.locator('#rise').fill('250');pg.locator('#solve').click();assert '360' in pg.locator('#status').inner_text()
 pg.locator('#rise').fill('100');pg.locator('#rpm').fill('0');pg.locator('#solve').click();pg.locator('#angle').fill('50');assert float(pg.locator('#stats b').nth(2).inner_text())==0
 pg.locator('#rpm').fill('60');pg.locator('#mode').select_option('cycloid');pg.locator('#solve').click()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline geometry slider, dwell/360°, motion laws, invalid sum, zero rpm, 390px');b.close()
