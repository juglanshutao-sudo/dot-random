from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert abs(float(pg.locator('#stats b').first.inner_text())-88.29)<1e-6;assert pg.locator('#pressure path').first.get_attribute('fill')=='none'
 pg.get_by_role('button',name='部分浸没').click();assert abs(float(pg.locator('#stats b').first.inner_text())-39.24)<1e-6
 pg.get_by_role('button',name='水平板').click();assert float(pg.locator('#stats b').nth(1).inner_text())==1.5
 pg.get_by_role('button',name='无浸没').click();assert pg.locator('#stats b').nth(1).inner_text()=='未定义'
 pg.locator('#angle').fill('91');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
 pg.get_by_role('button',name='立板').click();pg.locator('#angle').fill('45');pg.locator('#h').fill('-.5');pg.locator('#solve').click();assert '部分浸没' in pg.locator('#status').inner_text()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline vertical/partial/horizontal/dry, angle, invalidation, 390px');b.close()
