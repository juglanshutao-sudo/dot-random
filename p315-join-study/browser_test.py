from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,accept_downloads=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert '相同' in q.locator('#status').inner_text()
 q.locator('#kind').select_option('disjoint');assert q.locator('#results').is_hidden();q.locator('#run').click();assert '输出 0 对' in q.locator('#status').inner_text()
 q.locator('#kind').select_option('skew');q.locator('#n').fill('200');q.locator('#run').click()
 with q.expect_download() as d:q.locator('#export').click()
 r=json.loads(d.value.path().read_text());assert sorted(r['hash']['pairs'])==sorted(r['merge']['pairs']) and len(r['a'])==200
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#seed').fill('');q.locator('#run').click();assert q.locator('#results').is_hidden() and q.locator('#export').is_disabled()
 assert not err and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS actual disjoint/skew, max n=200, matching exported multiset, stale/invalid, offline dual widths');b.close()
