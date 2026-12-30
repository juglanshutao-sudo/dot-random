from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert pg.locator('#hex').input_value()=='41 E4 B8 AD F0 9F 98 80';assert pg.locator('.group').count()==3
 pg.locator('#mode').select_option('le');assert pg.locator('#export').is_disabled();pg.locator('#encode').click();assert pg.locator('#hex').input_value()=='41 00 2D 4E 3D D8 00 DE'
 with pg.expect_download() as i:pg.locator('#export').click()
 assert Path(i.value.path()).read_bytes()=='A中😀'.encode('utf-16-le')
 pg.locator('#decode').click();assert pg.locator('#text').input_value()=='A中😀'
 pg.locator('#invalid').click();assert '非法Unicode标量' in pg.locator('#status').inner_text();assert pg.locator('#export').is_disabled()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS exact UTF8, UTF16LE, roundtrip, binary download, invalid/stale, mobile/offline');b.close()
