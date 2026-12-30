from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True,accept_downloads=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert '候选 5 · 实际 4' in q.locator('#summary').inner_text()
 with q.expect_download() as dl:q.locator('#export').click()
 text=Path(dl.value.path()).read_bytes();assert b'EXDATE:20270115T090000Z\r\n' in text and b'RRULE:FREQ=WEEKLY;INTERVAL=2;BYDAY=MO,FR;WKST=MO;COUNT=5\r\n' in text and b'DTEND:20270101T100000Z' in text
 q.locator('#stop').select_option('until');q.locator('#end').fill('20270115T090000Z');q.locator('#run').click();assert '候选 3 · 实际 2' in q.locator('#summary').inner_text()
 q.locator('#days').fill('MO');q.locator('#run').click();assert q.locator('#export').is_disabled() and 'DTSTART' in q.locator('#error').inner_text()
 q.locator('#days').fill('MO,FR');q.locator('#run').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS COUNT/EXDATE, inclusive UNTIL, valid ICS download, invalid BYDAY and stale export disabled, offline dual widths');b.close()
