from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert 'A > B' in pg.locator('#comp').inner_text();assert pg.locator('.row').count()==8
 with pg.expect_download() as i:pg.locator('#export').click()
 lines=Path(i.value.path()).read_text().splitlines();assert lines[-2:]==['9007199254740992.0.0','9007199254740993.0.0'];assert lines.index('1.0.0+build.2')<lines.index('1.0.0+build.1')
 pg.locator('#a').fill('1.0.0+2');pg.locator('#b').fill('1.0.0+1');pg.locator('#compare').click();assert '优先级' in pg.locator('#comp').inner_text()
 pg.locator('#versions').fill('1.0.0-01');assert pg.locator('#export').is_disabled();pg.locator('#run').click();assert '前导零' in pg.locator('#status').inner_text()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS long numeric, pre-release, stable build ties, invalid/stale, export, mobile/offline');b.close()
