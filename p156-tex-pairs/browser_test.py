from pathlib import Path
import os,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert '0 项结构错误/ 0 项提醒' in pg.locator('#status').inner_text()
 with pg.expect_download() as i:pg.locator('#export').click()
 d=json.loads(Path(i.value.path()).read_text());assert d['counts']['sized']==3 and d['counts']['environment']==1
 pg.locator('#bad').click();assert 'mismatch' in pg.locator('#issues').inner_text() and 'alignment-boundary' in pg.locator('#issues').inner_text()
 pg.locator('#tex').fill(r'\input{secret.tex}');assert pg.locator('#export').is_disabled();pg.locator('#run').click();assert '提前停止' in pg.locator('#status').inner_text()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS sized/brace/env/math, comments, mismatch, alignment boundary, input stop, JSON, mobile/offline');b.close()
