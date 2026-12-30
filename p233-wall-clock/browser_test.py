from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert '05:30Z' in q.locator('#rows').inner_text() and '06:30Z' in q.locator('#rows').inner_text()
 q.locator('#gap').click();assert '0 个候选' in q.locator('#state').inner_text()
 q.locator('#half').click();assert 'UTC+11:00' in q.locator('#rows').inner_text() and 'UTC+10:30' in q.locator('#rows').inner_text()
 q.locator('#cross').click();assert '2025-12-31T18:40Z' in q.locator('#rows').inner_text()
 q.locator('#zone').select_option('UTC');q.locator('#run').click();assert '2026-01-01T00:10Z' in q.locator('#rows').inner_text()
 q.locator('#local').fill('2026-02-30T00:00');q.locator('#run').click();assert q.locator('#rows div').count()==0 and '无效' in q.locator('#error').inner_text()
 q.locator('#fold').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS gap, fold, half-hour repeat, date-cross, UTC, invalid, offline 1440/320');b.close()
