from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True,accept_downloads=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert q.locator('#exact').inner_text()=='0.(3)'
 q.locator('[data-s="1/97,10"]').click();assert '截断' in q.locator('#kind').inner_text()
 q.locator('[data-s="9007199254740993,10"]').click();assert '整数不同' in q.locator('#status').inner_text()
 q.locator('#base').fill('37');q.locator('#run').click();assert q.locator('#result').is_hidden()
 with q.expect_download() as dl:q.locator('#export').click()
 assert json.loads(Path(dl.value.path()).read_text())==json.loads((root/'evidence/experiment.json').read_text())
 q.locator('[data-s="0.1,2"]').click();assert q.locator('#exact').inner_text()=='0.0(0011)'
 q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 for s,r in [('1152921504606846976','3'),('999999999999999999999999999999','2')]:
  q.locator('#source').fill(s);q.locator('#base').fill(r);q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and q.locator('#status').evaluate('e=>e.scrollWidth<=e.clientWidth')
 q.locator('[data-s="0.1,2"]').click();q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 for s,r in [('1152921504606846976','3'),('999999999999999999999999999999','2')]:
  q.locator('#source').fill(s);q.locator('#base').fill(r);q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and q.locator('#status').evaluate('e=>e.scrollWidth<=e.clientWidth')
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS finite-cap, counterexample, invalid, exact full JSON export, binary cycle, long integer both widths no overflow, offline dual widths');b.close()
