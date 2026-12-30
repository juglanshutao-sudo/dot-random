from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert pg.locator('#frame').input_value()=='1800' and '00:00:59;29' in pg.locator('#neighbors').inner_text()
 pg.locator('#tc').fill('00:01:00;01');pg.locator('#decode').click();assert '无效编号' in pg.locator('#status').inner_text()
 pg.locator('#fps').select_option('60');pg.locator('#boundary').click();assert pg.locator('#tc').input_value()=='00:01:00;04' and pg.locator('#frame').input_value()=='3600'
 pg.locator('#ten').click();assert pg.locator('#frame').input_value()=='35964' and pg.locator('#tc').input_value()=='00:10:00;00'
 pg.locator('#mode').select_option('ndf');pg.locator('#tc').fill('01:00:00:00');pg.locator('#decode').click();assert pg.locator('#frame').input_value()=='216000' and '3603.600000' in pg.locator('#stats').inner_text()
 pg.locator('#fps').select_option('30');pg.locator('#mode').select_option('df');pg.locator('#boundary').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':320,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS DF/59.94 boundaries, skipped invalid labels, NDF actual seconds, 1440/320 offline');b.close()
