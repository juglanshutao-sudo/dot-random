from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,accept_downloads=True,viewport={'width':1440,'height':950});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert '一致' in q.locator('#status').inner_text()
 q.locator('#kind').select_option('disjoint');assert q.locator('#result').is_hidden();q.locator('#k').fill('16');q.locator('#n').fill('100');q.locator('#run').click()
 with q.expect_download() as d:q.locator('#download').click()
 r=json.loads(d.value.path().read_text());assert r['heap']['out']==r['pair']['out'] and len(r['heap']['out'])==1600
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':950});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#seed').fill('');q.locator('#run').click();assert q.locator('#result').is_hidden() and q.locator('#download').is_disabled()
 assert not err and all(x.startswith(('file:','blob:')) for x in req);print('PASS real browser max 1600 stable records, JSON download, stale/invalid, offline dual widths');b.close()
