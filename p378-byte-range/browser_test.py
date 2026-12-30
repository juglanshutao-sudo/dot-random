from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert '900-999/1000' in q.locator('#headers').inner_text()
 for header,n,expected in [('bytes=-5','100','206'),('bytes=100-','100','416'),('bytes=4-2','100','200'),('bytes=-1','0','200'),('bytes='+('9'*60)+'-','1'+'0'*59,'416')]:
  q.locator('#n').fill(n);q.locator('#header').fill(header);assert q.locator('#result').is_hidden();q.locator('#run').click();assert q.locator('#code').inner_text().startswith(expected)
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 q.locator('#method').select_option('HEAD');q.locator('#run').click();assert q.locator('#code').inner_text().startswith('200')
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual 206/416/200, suffix, zero, large BigInt, HEAD, stale, offline dual widths');b.close()
