from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 for btn in ['odd','negative','solid']:
  q.locator('#'+btn).click();assert '差异 0' in q.locator('#measure').inner_text() and 'getTotalLength 300' in q.locator('#measure').inner_text()
 q.locator('#pattern').fill('-1 2');q.locator('#run').click();assert q.locator('#result').is_hidden()
 q.locator('#odd').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS actual SVG length/centerline stroke, odd/negative/solid, invalid, offline 1440/320');b.close()
