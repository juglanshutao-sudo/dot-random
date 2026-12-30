from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert 'build/keep.txt · 忽略' in q.locator('#rows').inner_text() and '父目录 build/' in q.locator('#rows').inner_text()
 q.locator('#reopen').click();assert 'build/keep.txt · 未忽略' in q.locator('#rows').inner_text()
 q.locator('#rules').fill('**/x');q.locator('#run').click();assert '不支持' in q.locator('#error').inner_text() and not q.locator('#rows .row').count()
 q.locator('#blocked').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':844});q.locator('#rules').fill('*.txt');q.locator('#paths').fill('/'.join(['a'*200]*20)+'.txt');q.locator('#run').click();assert '不支持' in q.locator('#error').inner_text()
  q.locator('#paths').fill('/'.join(['a'*190]*20)+'.txt');q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and q.locator('#rows .row').first.evaluate('e=>e.scrollWidth<=e.clientWidth')
 q.locator('#blocked').click();q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS ancestor exclusion/reopen, unsupported patterns, long valid paths both widths, offline');b.close()
