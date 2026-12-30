from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1050});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert 'D1、D4' in pg.locator('#status').inner_text()
 pg.get_by_role('button',name='负峰').click();assert 'D2、D3' in pg.locator('#status').inner_text();assert float(pg.locator('#point b').nth(1).inner_text())==12
 pg.get_by_role('button',name='过零').click();assert float(pg.locator('#point b').nth(2).inner_text())==0
 pg.locator('#Vp').fill('0');pg.locator('#solve').click();assert '无振荡' in pg.locator('#stats').inner_text()
 pg.locator('#R').fill('');pg.locator('#solve').click();assert pg.locator('#pos').is_disabled()
 pg.locator('#Vp').fill('12');pg.locator('#R').fill('100');pg.locator('#solve').click();pg.get_by_role('button',name='正峰').click()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline positive/negative paths, zero crossing/input, blank invalidate, 390px');b.close()
