from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errs=[];req=[]
 q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert '2027-01-01T08:15Z' in q.locator('#rows div').first.inner_text()
 q.locator('#or').click();assert '日期 OR' in q.locator('#summary').inner_text() and '2027-01-13T00:00Z' in q.locator('#rows div').nth(1).inner_text()
 q.locator('#leap').click();assert '2028-02-29T00:00Z' in q.locator('#rows div').first.inner_text()
 q.locator('#none').click();assert '未找到更多' in q.locator('#summary').inner_text() and q.locator('#rows div').count()==0
 q.locator('#expr').fill('60 * * * *');q.locator('#run').click();assert '越界' in q.locator('#error').inner_text()
 q.locator('#expr').fill('*/15 8-9 * * *');q.locator('#anchor').fill('2027-01-01T08:00');q.locator('#run').click()
 q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS step, OR, leap, no match, invalid, offline 1440/320');b.close()
