from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert float(pg.locator('#stats b').first.inner_text())==15
 pg.get_by_role('button',name='凸透镜虚像').click();assert float(pg.locator('#stats b').first.inner_text())==-10
 pg.get_by_role('button',name='凹透镜').click();assert float(pg.locator('#stats b').first.inner_text())==-7.5
 pg.get_by_role('button',name='恰在焦点').click();assert pg.locator('#stats b').first.inner_text()=='未定义'
 pg.locator('#u').fill('10.00001');pg.locator('#solve').click();assert '绘图区外' in pg.locator('#viewport').inner_text()
 pg.locator('#f').fill('0');pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
 pg.get_by_role('button',name='凸透镜虚像').click();pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline real/virtual/diverging/focus, near focus overflow viewport, invalid f, 390px');b.close()
