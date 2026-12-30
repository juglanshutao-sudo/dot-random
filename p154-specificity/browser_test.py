from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert pg.locator('.tuple').count()==6
 assert pg.locator('.tuple').first.locator('span').all_inner_texts()==['ID 1','类等 3','类型等 3']
 pg.locator('#source').fill(':where(#x) .y\n:is(.x,#y)');pg.locator('#run').click();assert pg.locator('.tuple').first.locator('span').all_inner_texts()==['ID 1','类等 0','类型等 0'];assert pg.locator('.tuple').nth(1).locator('span').all_inner_texts()==['ID 0','类等 1','类型等 0']
 pg.locator('#bad').click();assert pg.locator('.bad').count()==3
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS specificity tuples, :where/:is, error list, desktop/mobile and offline');b.close()
