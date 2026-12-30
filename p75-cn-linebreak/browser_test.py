from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':950},accept_downloads=True);errs=[];req=[]
 page.on('pageerror',lambda e:errs.append(str(e)));page.on('request',lambda r:req.append(r.url));page.goto((root/'index.html').as_uri())
 page.locator('#text').fill('甲乙丙，丁戊');page.locator('#cols').fill('3');page.locator('#run').click();assert page.locator('#ncount').inner_text()=='1 处';assert page.locator('#scount').inner_text()=='0 处'
 with page.expect_download() as info:page.locator('#export').click()
 assert Path(info.value.path()).read_text().replace('\n','')=='甲乙丙，丁戊'
 page.locator('#bad').click();assert page.locator('#scount').inner_text()=='2 处'
 page.locator('#cols').fill('');assert page.locator('#export').is_disabled();page.locator('#run').click();assert '列宽' in page.locator('#status').inner_text()
 page.locator('#reset').click();page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS naive vs rules + original text + unsatisfiable + TXT + mobile/offline');b.close()
