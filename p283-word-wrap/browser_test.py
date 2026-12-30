from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True,accept_downloads=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 a=json.loads((root/'evidence/experiment.json').read_text());r=next(x for x in a if not x['lastCost'] and x['optimal']['cost']<x['greedy']['cost']);assert 'Greedy '+str(r['greedy']['cost'])+' / DP '+str(r['optimal']['cost']) in q.locator('#status').inner_text()
 q.locator('#source').fill('abc');q.locator('#width').fill('6');q.locator('#last').select_option('cost');q.locator('#run').click();assert 'Greedy 9 / DP 9' in q.locator('#status').inner_text()
 q.locator('#last').select_option('free');q.locator('#run').click();assert 'Greedy 0 / DP 0' in q.locator('#status').inner_text()
 with q.expect_download() as dl:q.locator('#export').click()
 assert json.loads(Path(dl.value.path()).read_text())==a
 q.locator('#example').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':844});q.locator('#source').fill('a'*80);q.locator('#width').fill('80');q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and q.locator('#greedy .row').first.evaluate('e=>e.scrollWidth<=e.clientWidth')
 q.locator('#width').fill('79');q.locator('#run').click();assert q.locator('#result').is_hidden()
 q.locator('#example').click();q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS seeded strict improvement, last-line mode, raw JSON export, long word dual widths, invalid, offline');b.close()
