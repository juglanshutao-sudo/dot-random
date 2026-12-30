from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1440,'height':1000});e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert float(pg.locator('#stats b').nth(2).inner_text())==200
 pg.get_by_role('button',name='载架固定').click();assert float(pg.locator('#stats b').nth(1).inner_text())==-240
 pg.get_by_role('button',name='刚体同转').click();assert '刚体同转' in pg.locator('#status').inner_text()
 pg.locator('#pos').fill('45');assert pg.locator('#gears circle').count()>4
 pg.locator('#R').fill('73');pg.locator('#solve').click();assert pg.locator('#pos').is_disabled()
 pg.locator('#geometry').click();pg.locator('#solve').click();assert not pg.locator('#pos').is_disabled()
 pg.get_by_role('button',name='齿圈固定').click();pg.locator('#pos').fill('0');pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':320,'height':800});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline ring/carrier lock, rigid corotation, geometry reject, slider, 1440/320');b.close()
