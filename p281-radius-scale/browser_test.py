from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert '差异 0' in q.locator('#check').inner_text()
 q.locator('#small').click();assert '系数 1' in q.locator('#factor').inner_text() and '差异 0' in q.locator('#check').inner_text()
 q.locator('#w').fill('40');q.locator('#h').fill('40')
 for i in range(4):
  q.locator('#x'+str(i)).fill('1000');q.locator('#y'+str(i)).fill('1000')
 q.locator('#run').click();assert '系数 0.02' in q.locator('#factor').inner_text() and '差异 0' in q.locator('#check').inner_text()
 q.locator('#w').fill('100');q.locator('#h').fill('100')
 for i in range(4):
  q.locator('#x'+str(i)).fill('100' if i%2==0 else '0');q.locator('#y'+str(i)).fill('100' if i%2==0 else '0')
 q.locator('#run').click();assert '差异 0' in q.locator('#check').inner_text()
 q.locator('#w').fill('0');q.locator('#run').click();assert q.locator('#result').is_hidden()
 q.locator('#sample').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:','about:')) for x in req);print('PASS native hit-test overlap/no overlap/extreme, invalid, offline dual widths');b.close()
