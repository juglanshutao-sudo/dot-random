from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert pg.locator('#px').inner_text()=='600 px'
 pg.locator('#context').select_option('font');assert pg.locator('#px').inner_text()=='30 px'
 pg.locator('#unit').select_option('em');pg.locator('#value').fill('2');assert pg.locator('#px').inner_text()=='40 px'
 pg.locator('#context').select_option('width');assert pg.locator('#px').inner_text()=='48 px'
 pg.locator('#element').fill('0');assert pg.locator('#result').is_hidden()
 pg.locator('#element').fill('24');pg.locator('#unit').select_option('%');pg.locator('#value').fill('150')
 pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':320,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS width/font percent/em bases, zero rejection, offline 1440/320');b.close()
