from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 def check():assert float(q.locator('#errorDiff').inner_text().split()[-1])<1e-4
 for order in ['TRS','TSR','RTS','RST','STR','SRT']:
  q.locator('#order').select_option(order);q.locator('#run').click();check()
 q.locator('#sx').fill('0');q.locator('#sy').fill('-2');q.locator('#run').click();check()
 q.locator('#sx').fill('6');q.locator('#run').click();assert q.locator('#result').is_hidden()
 q.locator('#sx').fill('1.4');q.locator('#sy').fill('0.7');q.locator('#order').select_option('TRS');q.locator('#run').click();check()
 q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS all six orders, shifted origin, zero/reflection, invalid, DOMMatrix, offline dual widths');b.close()
