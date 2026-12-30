from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert pg.locator('#preview tr').count()==3 and '草案\\|定稿' in pg.locator('#out').input_value()
 with pg.expect_download() as i:pg.locator('#export').click()
 assert Path(i.value.path()).read_text().strip()==pg.locator('#out').input_value()
 pg.locator('#tsv').click();assert 'A\\|B' in pg.locator('#out').input_value()
 pg.locator('#source').fill('x\ty\na');assert pg.locator('#export').is_disabled();pg.locator('#run').click();assert '列数' in pg.locator('#status').inner_text()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS align/escape/TSV/export/invalid/stale/mobile/offline');b.close()
