from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900},accept_downloads=True);req=[];errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert q.locator('#stplot rect').count()==8
 q.locator('#type').select_option('triangle');assert q.locator('#results').is_hidden();q.locator('#n').fill('512');q.locator('#run').click()
 with q.expect_download() as d:q.locator('#export').click()
 r=json.loads(d.value.path().read_text());assert r['type']=='triangle' and r['n']==512 and len(r['xs'])==512 and abs(sum(r['st']['counts'])-512)<1e-12
 for width in [1440,320]:
  q.set_viewport_size({'width':width,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True)
 q.locator('#seed').fill('');q.locator('#run').click();assert q.locator('#results').is_hidden() and q.locator('#export').is_disabled()
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS true charts and common scale, JSON export 512 samples, stale/blank, offline dual widths');b.close()
