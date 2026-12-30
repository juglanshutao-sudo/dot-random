from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert pg.locator('.tile').count()==3 and '验证通过' in pg.locator('#status').inner_text()
 assert pg.locator('[data-id="Head"]').evaluate('(e)=>getComputedStyle(e).gridColumn')=='1 / 5'
 assert pg.locator('[data-id="Main"]').evaluate('(e)=>getComputedStyle(e).gridRow')=='2 / 4'
 with pg.expect_download() as i:pg.locator('#export').click()
 assert 'grid-column: 2 / 5' in Path(i.value.path()).read_text()
 pg.locator('#bad').click();assert '越界：Over' in pg.locator('#issues').inner_text() and pg.locator('.tile.conflict').count()==2 and pg.locator('#export').is_disabled()
 pg.locator('#items').fill('x{},1,1,1,1');pg.locator('#run').click();assert '安全ID' in pg.locator('#status').inner_text()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS actual CSS grid-line computed style, conflict/outside, safe ID, CSS export, mobile/offline');b.close()
