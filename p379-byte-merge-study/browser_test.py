from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,accept_downloads=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert '精确可逆' in q.locator('#status').inner_text()
 q.locator('#profile').select_option('zh');q.locator('#budget').fill('48');assert q.locator('#result').is_hidden();q.locator('#run').click()
 with q.expect_download() as d:q.locator('#download').click()
 r=json.loads(d.value.path().read_text());v=[bytes([i]) for i in range(256)]
 for a,right,id,n in r['merges']:assert id==len(v);v.append(v[a]+v[right])
 assert all(b''.join(v[i] for i in t).decode()==s for s,t in zip(r['heldout'],r['heldoutTokens']))
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 q.locator('#budget').fill('');q.locator('#run').click();assert q.locator('#result').is_hidden() and q.locator('#download').is_disabled()
 assert not err and all(x.startswith(('file:','blob:')) for x in req);print('PASS actual BPE train heldout export and independent token byte reconstruction, stale/invalid, offline dual widths');b.close()
