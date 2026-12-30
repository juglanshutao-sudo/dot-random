from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert q.locator('#code').inner_text().startswith('304')
 q.locator('#inm').fill('"other"');q.locator('#ims').fill('Tue, 01 Dec 2026 11:00:00 GMT');assert q.locator('#result').is_hidden();q.locator('#run').click();assert q.locator('#code').inner_text().startswith('200')
 q.locator('#inm').fill('');q.locator('#run').click();assert q.locator('#code').inner_text().startswith('304')
 q.locator('#method').select_option('HEAD');q.locator('#inm').fill('"other"');q.locator('#run').click();assert '无表示主体' in q.locator('#body').inner_text()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#inm').fill('*, "x"');q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual weak match, priority over date, date-only, HEAD no body, malformed, offline dual widths');b.close()
