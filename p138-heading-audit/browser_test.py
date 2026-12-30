from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert '不是标题' not in pg.locator('#outline').inner_text() and '跳级' in pg.locator('#issues').inner_text()
 assert '重复' in pg.locator('#issues').inner_text() and '空标题' in pg.locator('#issues').inner_text()
 with pg.expect_download() as i:pg.locator('#export').click()
 assert '[H1 · 行 1] 研究笔记' in Path(i.value.path()).read_text()
 pg.locator('#source').fill('## X\n#### Y\n## Z');assert pg.locator('#export').is_disabled();pg.locator('#run').click();assert pg.locator('#issues .issue').count()==2
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS ATX, fence ignored, jump/duplicate/empty, TXT, stale, mobile/offline');b.close()
