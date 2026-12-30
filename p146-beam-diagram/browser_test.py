from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert float(pg.locator('#stats b').first.inner_text())==14.25
 pg.get_by_role('button',name='集中例').click();assert float(pg.locator('#point b').first.inner_text())==6;assert float(pg.locator('#point b').nth(1).inner_text())==-6
 pg.get_by_role('button',name='均布例').click();assert float(pg.locator('#point b').last.inner_text())==32
 pg.locator('#pos').fill('1000');assert abs(float(pg.locator('#point b').last.inner_text()))<1e-8
 pg.get_by_role('button',name='混合例').click();pg.locator('#add').click();pg.locator('#solve').click();assert pg.locator('.part').count()==3
 pg.get_by_role('button',name='删除载荷 3').click();pg.locator('#solve').click();assert pg.locator('.part').count()==2
 pg.locator('[data-k=w]').first.fill('');pg.locator('#solve').click();assert pg.locator('#pos').is_disabled()
 pg.get_by_role('button',name='混合例').click();pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline mixed/point/UDL, jump, endpoint, add/remove, invalidation, 390px');b.close()
