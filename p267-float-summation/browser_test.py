from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True,accept_downloads=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert 'naive：0 · 误差 -1' in q.locator('#rows').inner_text() and 'kahan：0 · 误差 -1' in q.locator('#rows').inner_text()
 q.locator('#better').click();assert 'kahan：2 · 误差 0' in q.locator('#rows').inner_text()
 q.locator('#decimal').click();assert '3/10' in q.locator('#dec').inner_text() and '3/10' not in q.locator('#bin').inner_text()
 with q.expect_download() as dl:q.locator('#export').click()
 assert json.loads(Path(dl.value.path()).read_text())==json.loads((root/'evidence/experiment.json').read_text())
 q.locator('#cancel').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':844});q.locator('#source').fill('9'*30+'e100 1e-100');q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and q.locator('#dec').evaluate('e=>e.scrollWidth<=e.clientWidth') and q.locator('#bin').evaluate('e=>e.scrollWidth<=e.clientWidth')
 q.locator('#source').fill('NaN');q.locator('#run').click();assert q.locator('#result').is_hidden()
 q.locator('#cancel').click();q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS cancellation/Kahan counterexample, improvement, decimal vs binary, full JSON export, long rational both widths, offline');b.close()
