from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1440,'height':1000});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert float(pg.locator('#result tr').nth(1).locator('td').nth(1).inner_text())>float(pg.locator('#result tr').first.locator('td').nth(1).inner_text())
 pg.get_by_role('button',name='抬高').click();assert pg.locator('#head polyline').count()==3
 pg.get_by_role('button',name='静液').click();assert float(pg.locator('#point b').nth(2).inner_text())==0
 pg.get_by_role('button',name='水平缩扩').click();pg.locator('#Q').fill('50');pg.locator('#D2').fill('.02');pg.locator('#solve').click();assert '绝压≤0' in pg.locator('#status').inner_text()
 pg.locator('#D2').fill('0');pg.locator('#solve').click();assert pg.locator('#pos').is_disabled()
 pg.get_by_role('button',name='抬高').click();pg.locator('#pos').fill('100')
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':320,'height':800});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline throat acceleration, HGL/EGL, static, impossible pressure, invalidation, 1440/320');b.close()
