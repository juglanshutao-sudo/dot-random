from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,accept_downloads=True,viewport={'width':1440,'height':900});req=[];err=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert '完全可逆' in q.locator('#streamstat').inner_text() and '不同' in q.locator('#sepstat').inner_text()
 q.locator('#tail').fill('1');assert q.locator('#result').is_hidden();q.locator('#run').click();assert '替代 1' in q.locator('#streamstat').inner_text() and '抛错' in q.locator('#streamstat').inner_text()
 with q.expect_download() as d:q.locator('#download').click()
 r=json.loads(d.value.path().read_text());assert bytes(r['bytes']).decode('utf-8','replace')==r['stream']
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 q.locator('#size').fill('');q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith(('file:','blob:')) for x in req);print('PASS actual TextDecoder split and truncation, export exact independent Python, stale blank, offline dual widths');b.close()
