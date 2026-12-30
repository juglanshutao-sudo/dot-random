from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert float(pg.locator('#stats b').nth(2).inner_text())==0
 pg.locator('#mode').select_option('isoV');assert pg.locator('#V2').is_disabled();pg.locator('#solve').click();assert float(pg.locator('#stats b').first.inner_text())==0
 pg.locator('#mode').select_option('isoP');pg.locator('#solve').click();assert float(pg.locator('#states tr').first.locator('td').nth(1).inner_text())==float(pg.locator('#states tr').last.locator('td').nth(1).inner_text())
 pg.locator('#mode').select_option('adia');pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(1).inner_text())==0
 pg.get_by_role('button',name='压缩例').click();assert float(pg.locator('#stats b').first.inner_text())<0
 pg.locator('#pos').fill('0');assert float(pg.locator('#point b').nth(1).inner_text())==10
 pg.locator('#gamma').fill('1');pg.locator('#solve').click();assert pg.locator('#pos').is_disabled()
 pg.locator('#gamma').fill('1.4');pg.get_by_role('button',name='膨胀例').click();pg.locator('#pos').fill('400')
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline four paths, signed compression, cursor, invalidation, 390px');b.close()
