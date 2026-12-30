from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True,accept_downloads=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert q.locator('#exact').inner_text()=='1.01' and q.locator('#approx').inner_text()=='1.00'
 q.locator('#negative').click();assert q.locator('#exact').inner_text()=='-2'
 q.locator('#mode').select_option('away');q.locator('#run').click();assert q.locator('#exact').inner_text()=='-3'
 q.locator('#large').click();assert '不同' in q.locator('#status').inner_text()
 with q.expect_download() as dl:q.locator('#export').click()
 assert json.loads(Path(dl.value.path()).read_text())==json.loads((root/'evidence/experiment.json').read_text())
 q.locator('#tie').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':844});q.locator('#source').fill('9'*30+'.'+'9'*30);q.locator('#places').fill('10');q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and q.locator('#status').evaluate('e=>e.scrollWidth<=e.clientWidth')
 q.locator('#places').fill('11');q.locator('#run').click();assert q.locator('#result').is_hidden()
 q.locator('#tie').click();q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS same direction ties/negative/large, raw export identical, long input both widths, invalid, offline');b.close()
