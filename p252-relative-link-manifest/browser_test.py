from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True,accept_downloads=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert '清单存在 4' in q.locator('#summary').inner_text() and '目标无效 1' in q.locator('#summary').inner_text()
 assert 'assets/my photo.png?raw=1#view' in q.locator('#rows').inner_text()
 with q.expect_download() as dl:q.locator('#export').click()
 a=json.loads(Path(dl.value.path()).read_text());assert a['rows'][0]['path']=='assets/my photo.png' and a['rows'][0]['fragment']=='#view'
 q.locator('#md').fill('[x](%2e%2e/%2e%2e/x)\n[x](a%2Fb.txt)');q.locator('#run').click();assert '目标无效 2' in q.locator('#summary').inner_text()
 q.locator('#sample').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':844});q.locator('#md').fill('[x]('+'a'*1999+')');q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and q.locator('#rows .row').first.evaluate('e=>e.scrollWidth<=e.clientWidth')
 q.locator('#md').fill('unsupported line');assert q.locator('#export').is_disabled()
 q.locator('#sample').click();q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS query/fragment, once-decoded paths, traversal/encoded separator rejected, raw JSON export, long paths dual widths, offline');b.close()
