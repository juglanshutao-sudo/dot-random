from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 q.locator('#source').fill('👨‍👩‍👧‍👦');assert [q.locator('#'+k).inner_text() for k in ['units','points','count']]==['11','7','1']
 q.locator('[data-s=crlf]').click();assert [q.locator('#'+k).inner_text() for k in ['units','points','count']]==['4','4','3'];assert 'U+000D U+000A' in q.locator('#rows').inner_text()
 q.locator('[data-s=empty]').click();assert q.locator('#count').inner_text()=='0'
 q.locator('[data-s=mix]').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS family, raw CRLF, empty, mixed multilingual, offline 1440/320');b.close()
