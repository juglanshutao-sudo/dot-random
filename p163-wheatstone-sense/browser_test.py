from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1440,'height':1000});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert float(pg.locator('#stats b').nth(2).inner_text())<0
 pg.locator('#slider').fill('0');assert float(pg.locator('#stats b').nth(2).inner_text())==0
 pg.locator('#R1').fill('120');pg.get_by_role('button',name='使基准平衡').click();assert abs(float(pg.locator('#stats b').nth(2).inner_text()))<1e-10
 pg.locator('#R1').fill('3');pg.locator('#R2').fill('7.9');pg.locator('#R3').fill('7');pg.get_by_role('button',name='使基准平衡').click()
 assert '基准平衡' in pg.locator('#status').inner_text()
 q=float(pg.locator('#R4').input_value());pg.locator('#R4').fill(str(q+1e-10));pg.locator('#solve').click();assert '基准非零' in pg.locator('#status').inner_text()
 pg.locator('#slider').fill('10');assert float(pg.locator('#checks b').last.inner_text())>0
 pg.locator('#Vs').fill('0');pg.locator('#solve').click();assert float(pg.locator('#stats b').nth(2).inner_text())==0
 pg.locator('#R1').fill('');pg.locator('#solve').click();assert pg.locator('#slider').is_disabled()
 pg.get_by_role('button',name='默认').click();pg.locator('#pct').fill('0.03');pg.locator('#solve').click();assert abs(float(pg.locator('#slider').input_value())-.03)<1e-12
 pg.get_by_role('button',name='默认').click();pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':320,'height':800});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline bridge baseline, balance, slider, linear error, zero supply, invalidation, 1440/320');b.close()
