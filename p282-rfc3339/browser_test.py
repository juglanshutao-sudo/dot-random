from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert q.locator('#utc').inner_text()=='2026-12-31T17:00:00.123456789Z'
 q.locator('#before').click();assert q.locator('#ns').inner_text()=='Unix ns: -1'
 for btn,msg in [('unknown','未知本地偏移'),('leap','闰秒')]:
  q.locator('#'+btn).click();assert q.locator('#result').is_hidden() and msg in q.locator('#error').inner_text()
 q.locator('#source').fill('2027-02-30T00:00:00Z');q.locator('#run').click();assert '不存在' in q.locator('#error').inner_text()
 q.locator('#before').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS cross-date offset, exact negative nanosecond, leap/unknown offset/calendar rejected, offline dual widths');b.close()
