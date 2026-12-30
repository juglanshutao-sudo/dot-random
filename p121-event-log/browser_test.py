from pathlib import Path
import os,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert pg.locator('#spans .span').count()==1 and '700 ms' in pg.locator('#spans').inner_text()
 assert '重复起止点' in pg.locator('#issues').inner_text() and '输入乱序' in pg.locator('#issues').inner_text()
 with pg.expect_download() as i:pg.locator('#export').click()
 d=json.loads(Path(i.value.path()).read_text());assert len(d['events'])==6 and d['spans'][0]['duration']==700
 pg.locator('#bad').click();assert '无效UTC' in pg.locator('#status').inner_text() and pg.locator('#export').is_disabled()
 pg.locator('#reset').click();pg.locator('#log').fill('');assert pg.locator('#export').is_disabled()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS span/duration, duplicates, order, JSON, invalid/stale, mobile/offline');b.close()
