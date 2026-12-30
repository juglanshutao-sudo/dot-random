from pathlib import Path
import os,csv
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 page.on('pageerror',lambda e:errs.append(str(e)));page.on('request',lambda r:req.append(r.url));page.goto((root/'index.html').as_uri())
 assert page.locator('#rows tr').count()==8 and page.locator('#rows .gap').count()==1 and page.locator('#rows .conflict').count()==1 and page.locator('#rows .same').count()==1
 page.locator('#filter').select_option('冲突');assert page.locator('#rows tr').count()==1
 with page.expect_download() as info:page.locator('#export').click()
 assert len(list(csv.DictReader(Path(info.value.path()).read_text().splitlines())))==8
 page.locator('#clean').click();assert page.locator('#rows .gap,#rows .conflict,#rows .same').count()==0
 page.locator('#rules').fill('2,-,-|A');assert page.locator('#export').is_disabled();page.locator('#run').click();assert '条件只能' in page.locator('#status').inner_text()
 page.locator('#reset').click();page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS gaps/conflicts/overlap + filter + full CSV + complete preset + invalid/stale + mobile/offline');b.close()
