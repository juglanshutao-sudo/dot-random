from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950});errors=[];req=[]
 pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert pg.locator('#normalText').inner_text()=='rgba(170,0,85,0.75)'
 assert pg.locator('#reverseText').inner_text()=='rgba(85,0,170,0.75)'
 assert pg.locator('#whiteText').inner_text()=='rgba(191.25,63.75,127.5,1)'
 pg.locator('#swap').click();assert pg.locator('#normalText').inner_text()=='rgba(85,0,170,0.75)'
 pg.locator('#sa').fill('0');pg.locator('#ba').fill('0');assert pg.locator('#normalText').inner_text()=='rgba(0,0,0,0)'
 pg.locator('#sa').fill('2');assert pg.locator('#result').is_hidden()
 pg.locator('#sa').fill('0.5');pg.locator('#ba').fill('0.5');pg.locator('#swap').click()
 pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':320,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS alpha order, flatten, zero/illegal, offline 1440/320');b.close()
