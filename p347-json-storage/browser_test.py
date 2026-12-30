from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json,gzip
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,accept_downloads=True,viewport={'width':1440,'height':900});req=[];err=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri());q.locator('#result').wait_for(state='visible')
 q.locator('#kind').select_option('unique');assert q.locator('#result').is_hidden();q.locator('#n').fill('1024');q.locator('#run').click();q.locator('#result').wait_for(state='visible')
 with q.expect_download() as d:q.locator('#download').click()
 r=json.loads(d.value.path().read_text());assert len(r['data'])==1024
 for k in ['row','column']:
  raw=gzip.decompress(bytes(r[k]['compressed']));assert raw==r['encoded'][k].encode() and len(raw)==r[k]['raw'] and len(r[k]['compressed'])==r[k]['gzip']
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#seed').fill('');q.locator('#run').click();assert q.locator('#result').is_hidden() and q.locator('#download').is_disabled()
 assert not err and all(x.startswith(('file:','blob:')) for x in req);print('PASS actual browser CompressionStream and Python decompression of exported max 1024 rows, dual width, stale blank');b.close()
