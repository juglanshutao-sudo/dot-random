from pathlib import Path
import os, math
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1000});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert pg.locator('#diagram rect').count()==2;assert float(pg.locator('#stats b').first.inner_text())==1875
 pg.get_by_role('button',name='偏心孔洞').click();assert abs(float(pg.locator('#stats b').first.inner_text())-(7000-144*math.pi))<.001
 pg.locator('[data-k=x]').nth(1).fill('0');assert pg.locator('#stats b').count()==0;pg.locator('#solve').click();assert '孔洞' in pg.locator('#status').inner_text()
 pg.get_by_role('button',name='三角拼接').click();assert pg.locator('#diagram polygon').count()==1
 pg.locator('[data-k=w]').first.fill('');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
 pg.get_by_role('button',name='L 截面').click();pg.locator('#add').click();pg.locator('#solve').click();assert pg.locator('#result tr').count()==3
 pg.get_by_role('button',name='删除组件 3').click();pg.locator('#solve').click();assert pg.locator('#result tr').count()==2
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline L, circular hole, triangle, add/remove, invalid hole, blank input, stale invalidation, 390px');b.close()
