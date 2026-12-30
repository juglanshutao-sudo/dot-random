from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True,accept_downloads=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert '匹配行 1, 2' in q.locator('#rows .row').nth(1).inner_text()
 q.locator('#query').fill('1');q.locator('#run').click();assert '匹配行 4' in q.locator('#rows .row').nth(1).inner_text() and '匹配行 3, 4' in q.locator('#rows .row').nth(3).inner_text()
 q.locator('#all').click();assert '唯一 162 / 168' in q.locator('#rows .row').first.inner_text()
 with q.expect_download() as dl:q.locator('#export').click()
 assert json.loads(Path(dl.value.path()).read_text())==json.loads((root/'evidence/experiment.json').read_text())
 q.locator('#example').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':844});q.locator('#source').fill('\n'.join(['x']*200));q.locator('#query').fill('x');q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and q.locator('#rows .row').first.evaluate('e=>e.scrollWidth<=e.clientWidth')
 q.locator('#example').click();q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS canonical and compatibility search separation, full dataset, export identical, long match list both widths, offline');b.close()
