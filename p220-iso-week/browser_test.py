from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert q.locator('#actual').inner_text()=='2020-W53-5';q.locator('#swap').click();assert q.locator('#actual').inner_text()=='2021-01-01'
 q.locator('#value').fill('2021-W53-1');q.locator('#run').click();assert '52周' in q.locator('#error').inner_text()
 q.locator('[data-s="forward,2000-02-29"]').click();assert q.locator('#actual').inner_text()=='2000-W09-2'
 q.locator('[data-s="forward,2018-12-31"]').click();assert q.locator('#actual').inner_text()=='2019-W01-1'
 q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS week year both directions, invalid week53, leap, date cross-year, offline dual widths');b.close()
