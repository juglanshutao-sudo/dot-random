from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert float(pg.locator('#result tr').first.locator('td').nth(3).inner_text())==6
 pg.get_by_role('button',name='相同介质').click();assert float(pg.locator('#result tr').first.locator('td').nth(1).inner_text())==float(pg.locator('#result tr').last.locator('td').nth(1).inner_text())
 pg.get_by_role('button',name='异质介质').click();Q=float(pg.locator('#stats b').nth(2).inner_text())
 pg.locator('#mode').select_option('Q');assert pg.locator('#V').is_disabled();pg.locator('#Q').fill(str(-Q));pg.locator('#solve').click();assert abs(float(pg.locator('#stats b').nth(1).inner_text())+12)<.001
 assert float(pg.locator('#stats b').last.inner_text())>0
 pg.locator('#d1').fill('0');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
 pg.get_by_role('button',name='异质介质').click()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline equal/mixed dielectric, Q/V, sign, positive energy, invalidation, 390px');b.close()
