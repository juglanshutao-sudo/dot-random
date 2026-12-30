from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950});errors=[];req=[]
 pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert pg.locator('#iso').inner_text()=='PT2H31M1.125S'
 pg.locator('[data-s="P1D"]').click();assert pg.locator('#result').is_hidden() and '锚点' in pg.locator('#status').inner_text()
 pg.locator('[data-s="-PT25H"]').click();assert pg.locator('#seconds').inner_text()=='-90000'
 pg.locator('[data-s="PT0.000000001S"]').click();assert pg.locator('#ns').inner_text()=='1'
 pg.locator('#source').fill('PT1H90M61.125S');pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 pg.set_viewport_size({'width':320,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS normalize, calendar rejection, negative, ns exact, offline desktop/mobile');b.close()
