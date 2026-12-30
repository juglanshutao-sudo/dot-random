from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert '1469922850259' in q.locator('#ts').inner_text()
 q.locator('#max').click();assert '281474976710655' in q.locator('#ts').inner_text() and '+010889' in q.locator('#iso').inner_text()
 q.locator('#time').fill('0');q.locator('#tail').fill('00000000000000000000');q.locator('#encode').click();assert q.locator('#id').inner_text()=='00000000000000000000000000'
 q.locator('#source').fill('8ZZZZZZZZZZZZZZZZZZZZZZZZZ');q.locator('#decode').click();assert q.locator('#result').is_hidden()
 q.locator('#source').fill('01ARZ3NDEKTSV4RRFFQ69G5FAV');q.locator('#decode').click();assert q.locator('#sorted').inner_text().splitlines()[0].startswith('0000000000')
 q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS canonical known/max/overflow, specified encode, sort, offline 1440/320');b.close()
