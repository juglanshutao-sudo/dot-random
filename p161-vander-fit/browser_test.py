from pathlib import Path
import os
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);e=[];req=[]
 pg.on('pageerror',lambda x:e.append(str(x)));pg.on('request',lambda x:req.append(x.url))
 pg.goto((r/'index.html').as_uri());assert pg.locator('#coeff tr').count()==6
 assert float(pg.locator('#results tr').last.locator('td').nth(1).inner_text())<float(pg.locator('#results tr').first.locator('td').nth(1).inner_text())
 pg.get_by_role('button',name='窄采样').click();assert '低于容差' in pg.locator('#results').inner_text()
 with pg.expect_download() as d:pg.locator('#download').click()
 assert Path(d.value.path()).read_text().startswith('x,b,A0,A1')
 pg.locator('#degree').fill('');pg.locator('#solve').click();assert pg.locator('#download').is_disabled()
 pg.locator('#degree').fill('5');pg.get_by_role('button',name='较宽采样').click();assert not pg.locator('#download').is_disabled()
 pg.screenshot(path=str(r/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':320,'height':800});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(r/'evidence/mobile.png'),full_page=True)
 assert not e,e;assert all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS offline QR/normal, degradation/CSV, invalidation, 1440/320');b.close()
