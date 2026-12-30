from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert '新鲜' in pg.locator('#status').inner_text() and '27 / 60' in pg.locator('#progress').inner_text()
 pg.locator('#mode').select_option('shared');pg.locator('#run').click();assert '27 / 30' in pg.locator('#progress').inner_text()
 pg.locator('#resident').fill('8');pg.locator('#run').click();assert '必须验证' in pg.locator('#status').inner_text()
 pg.locator('#nostore').click();assert '禁止存储' in pg.locator('#status').inner_text()
 pg.locator('#headers').fill('Cache-Control: max-age=1,max-age=2');pg.locator('#run').click();assert '重复指令' in pg.locator('#status').inner_text()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS private/shared age, expiry equality, no-store, duplicate rejection, mobile/offline');b.close()
