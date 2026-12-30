from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert float(pg.locator('#stats b').nth(2).inner_text())==2
 pg.locator('#pos').fill('50');assert float(pg.locator('#stats b').nth(2).inner_text())==1
 pg.locator('#swap').click();assert float(pg.locator('#result tr').nth(2).locator('td').last.inner_text())==20
 pg.locator('#F1').fill('0');pg.locator('#solve').click();assert float(pg.locator('#result tr').nth(2).locator('td').last.inner_text())==0
 pg.locator('#A2').fill('');pg.locator('#solve').click();assert pg.locator('#pos').is_disabled()
 pg.get_by_role('button',name='默认').click();assert not pg.locator('#pos').is_disabled()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline piston ratio, motion progress, reverse areas, zero force, invalidation, 390px');b.close()
