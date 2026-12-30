from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert float(pg.locator('#stats b').first.inner_text())==80
 pg.locator('#angle').fill('45');assert float(pg.locator('#stats b').last.inner_text())==-30
 pg.locator('#principal').click();assert abs(float(pg.locator('#stats b').last.inner_text()))<1e-8
 pg.locator('#maxShear').click();assert abs(float(pg.locator('#stats b').last.inner_text())-50)<1e-8
 pg.get_by_role('button',name='等双轴').click();assert pg.locator('#principal').is_disabled();assert float(pg.locator('#results tr').nth(5).locator('td').last.inner_text())==25
 pg.get_by_role('button',name='纯剪').click();pg.locator('#principal').click();assert float(pg.locator('#stats b').first.inner_text())==50
 pg.locator('#sx').fill('');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
 pg.get_by_role('button',name='默认').click();pg.locator('#angle').fill('25')
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline angle, principal, max shear, equal biaxial, pure shear, invalid/blank, 390px');b.close()
