from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 def check():
  assert len(q.locator('#rows tr').all())==5
  assert all(abs(float(r.locator('td').nth(3).inner_text()))<.001 for r in q.locator('#rows tr').all())
 check();q.locator('#reverse').click();check();assert '- 2.5vw' in q.locator('#css').inner_text()
 q.locator('#flat').click();check();q.locator('#w2').fill('320');q.locator('#run').click();assert q.locator('#result').is_hidden()
 for k,v in [('w1','320'),('s1','16'),('w2','1280'),('s2','40')]:q.locator('#'+k).fill(v)
 q.locator('#run').click();check();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:','about:')) for x in req);print('PASS actual iframe five viewport/font sizes, reversed/constant, invalid, dual width offline');b.close()
