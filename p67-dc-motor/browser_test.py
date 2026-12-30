from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1280,'height':1000});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert abs(float(pg.locator('#stats b').first.inner_text())-4.1666667)<1e-5
 assert pg.locator('#current text').nth(6).text_content()=='0'
 assert pg.evaluate("Array.from(document.querySelectorAll('#current text,#speed text')).every(el=>el.getBBox().x>=0 && el.getBBox().x+el.getBBox().width<=700)")
 pg.get_by_role('button',name='反向电源').click();assert float(pg.locator('#stats b').nth(1).inner_text())<0
 pg.get_by_role('button',name='零输入').click();assert float(pg.locator('#stats b').nth(1).inner_text())==0
 pg.get_by_role('button',name='解耦').click();assert float(pg.locator('#stats b').first.inner_text())==6
 pg.locator('#L').fill('');assert pg.locator('#cursor').is_disabled();pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
 pg.get_by_role('button',name='恢复默认').click();pg.locator('#cursor').fill('800');assert float(pg.locator('#point b').first.inner_text())==2
 pg.locator('#cursor').fill('200');assert abs(float(pg.locator('#power tr').last.locator('td').last.inner_text()))<1e-8
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline steady, reverse, zero input, decoupling, cursor/power balance, invalidation/blank rejection, 390px');b.close()
