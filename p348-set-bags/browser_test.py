from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':930});req=[];err=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert 'EXCEPT ALL (3行): 1, 2, NULL' in q.locator('#outputs').inner_text()
 q.locator('#a').fill('');q.locator('#b').fill('NULL,NULL');assert q.locator('#result').is_hidden();q.locator('#run').click();assert 'UNION ALL (2行): NULL, NULL' in q.locator('#outputs').inner_text()
 q.locator('#a').fill(','.join(['10000000']*200));q.locator('#b').fill(','.join(['10000000']*200));q.locator('#run').click();assert 'UNION ALL (400行)' in q.locator('#outputs').inner_text()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':930});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#a').fill('1,,2');q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual DISTINCT/ALL duplicates NULL, empty, max400 outputs wrapping, invalid stale, offline two widths');b.close()
