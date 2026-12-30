from playwright.sync_api import sync_playwright
from pathlib import Path
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':950});req=[];err=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((root/'index.html').as_uri())
 assert q.locator('.card').count()==6
 q.locator('#names').fill('LPT².txt\n'+'中'*86+'\n'+'a'*255+'\nabc ');assert q.locator('#results').is_hidden();q.locator('#run').click()
 assert '保留设备名' in q.locator('.card').nth(0).inner_text();assert '258 字节' in q.locator('.card').nth(1).inner_text();assert '末尾点' in q.locator('.card').nth(3).inner_text()
 for width in [1440,320]:
  q.set_viewport_size({'width':width,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True)
 assert not err and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS reserved with extension, superscript, UTF8-length boundary, 255-char wrap, trailing space, stale, offline');b.close()
