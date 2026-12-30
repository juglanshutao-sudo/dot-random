from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert q.locator('#encoded').inner_text()=='5Lit5paH8J+YgA=='
 q.locator('#bad').click();assert '未用位' in q.locator('#error').inner_text() and q.locator('#result').is_hidden()
 q.locator('#binary').click();assert q.locator('#encoded').inner_text()=='-_8' and '不是合法UTF-8' in q.locator('#text').inner_text()
 q.locator('#action').select_option('decode');q.locator('#source').fill('-_8');q.locator('#run').click();assert q.locator('#hex').inner_text()=='FB FF'
 q.locator('#source').fill('-_9');q.locator('#run').click();assert q.locator('#result').is_hidden()
 q.locator('#sample').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS multilingual UTF8, URL-safe binary, noncanonical pad bits, stale/illegal, offline dual widths');b.close()
