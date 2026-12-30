from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});req=[];err=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert '报告.txt' in q.locator('#selected').inner_text()
 q.locator('#header').fill("attachment; filename*=UTF-8''..%2Fdemo.txt");assert q.locator('#result').is_hidden();q.locator('#run').click();assert '路径' in q.locator('#warning').inner_text()
 q.locator('#header').fill('attachment; filename="'+('a'*2000)+'"');q.locator('#run').click()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 q.locator('#header').fill("attachment; filename*=UTF-8''%FF");q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual filename* precedence, safe advisory path, long wraps, invalid UTF8, offline dual widths');b.close()
