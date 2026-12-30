from playwright.sync_api import sync_playwright
from pathlib import Path
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':920});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert q.locator('#rows tr').nth(0).locator('td').nth(7).inner_text()=='3' and q.locator('#rows tr').nth(0).locator('td').nth(8).inner_text()=='7'
 assert q.locator('#rows tr').nth(3).locator('td').nth(7).inner_text()=='NULL'
 q.locator('#source').fill('b,1,0\na,NULL,NULL\na,1,-10000000\na,1,10000000');assert q.locator('#result').is_hidden();q.locator('#run').click();assert q.locator('#rows tr').nth(1).locator('td').nth(8).inner_text()=='0'
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':920});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#source').fill('a,1,1.2');q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS browser peer range/rows distinction, NULL sum, partition/reset, max signed, stale invalid, offline dual widths');b.close()
