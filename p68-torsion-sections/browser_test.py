from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1080});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert pg.locator('#result tr').count()==3
 pg.get_by_role('button',name='正负抵消').click();assert abs(float(pg.locator('#stats b').first.inner_text()))<1e-9
 assert float(pg.locator('#result tr').first.locator('td').nth(3).inner_text())==10
 assert float(pg.locator('#result tr').last.locator('td').nth(3).inner_text())==-10
 pg.get_by_role('button',name='空心轴').click();assert pg.locator('#shaft rect').count()==4
 pg.locator('[data-k=d]').first.fill('40');assert pg.locator('#stats b').count()==0;pg.locator('#solve').click();assert '内径' in pg.locator('#status').inner_text()
 pg.locator('[data-k=D]').first.fill('2.3');pg.locator('[data-k=d]').first.fill('2.2');pg.locator('#solve').click();assert pg.locator('#result tr').count()==2
 pg.locator('[data-k=d]').first.fill('2.21');pg.locator('#solve').click();assert '内径' in pg.locator('#status').inner_text()
 pg.get_by_role('button',name='阶梯轴').click();pg.locator('[data-k=T]').first.fill('');pg.locator('#solve').click();assert pg.locator('#result tr').count()==0
 pg.get_by_role('button',name='阶梯轴').click();pg.locator('#add').click();pg.locator('#solve').click();assert pg.locator('#result tr').count()==4
 pg.get_by_role('button',name='删除轴段 4').click();pg.locator('#solve').click();assert pg.locator('#result tr').count()==3
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline shaft, opposite signs cancellation, hollow, blank/invalid, stale invalidation, add/remove, 390px');b.close()
