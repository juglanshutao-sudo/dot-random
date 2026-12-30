from pathlib import Path
from playwright.sync_api import sync_playwright
import os,hashlib
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});req=[];err=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri());q.locator('#result').wait_for(state='visible')
 assert '完全一致' in q.locator('#status').inner_text()
 q.locator('#a').fill('{"\ufb33":1,"😀":2,"10":4}');q.locator('#b').fill('{"10":4,"😀":2,"\ufb33":1}');assert q.locator('#result').is_hidden();q.locator('#run').click();q.locator('#result').wait_for(state='visible')
 a=q.locator('#ca').inner_text();assert a=='{"10":4,"😀":2,"\ufb33":1}' and q.locator('#ha').inner_text().endswith(hashlib.sha256(a.encode()).hexdigest())
 q.locator('#a').fill('{"k":"'+('中'*1000)+'"}');q.locator('#run').click();q.locator('#result').wait_for(state='visible')
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 q.locator('#a').fill('{"a":1,"\\u0061":2}');q.locator('#run').click();assert q.locator('#result').is_hidden() and '重复' in q.locator('#status').inner_text()
 assert not err and all(x.startswith('file:') for x in req);print('PASS real WebCrypto digest compared Python SHA256, UTF16 order, long values, duplicates, async stale, offline dual widths');b.close()
