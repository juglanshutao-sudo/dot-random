from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 def check():
  assert all(abs(float(x.locator('td').nth(3).inner_text()))<.04 for x in q.locator('#rows tr').all())
 check();q.locator('#shrink').click();check();q.locator('#partial').click();check();assert '剩余 100 px' in q.locator('#summary').inner_text()
 q.locator('#width').fill('220');q.locator('#run').click();check();assert '剩余 -50 px' in q.locator('#summary').inner_text()
 q.locator('#width').fill('0');q.locator('#run').click();assert q.locator('#results').is_hidden() and '容器宽' in q.locator('#error').inner_text()
 q.locator('#grow').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS real DOM grow/shrink and partial sums both signs, invalid, offline dual widths');b.close()
