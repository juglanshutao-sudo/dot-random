from playwright.sync_api import sync_playwright
from pathlib import Path
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});req=[];err=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert q.locator('#out').inner_text()=='=SUM(B3:C4)+$B4+D$3+$D$4'
 q.locator('#src').fill('B2');q.locator('#dst').fill('A1');q.locator('#formula').fill('=A1&"A1"');assert q.locator('#result').is_hidden();q.locator('#run').click();assert q.locator('#out').inner_text()=='=#REF!&"A1"'
 q.locator('#formula').fill('="'+('a'*4000)+'"&$A$1');q.locator('#run').click()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');ours=q.locator('#out').evaluate('(x)=>x.scrollWidth<=x.clientWidth');assert ours;q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#formula').fill('=Sheet1!A2');q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual mixed/range/string, underflow and 4000 char wrap, unsupported sheet, stale and offline dual widths');b.close()
