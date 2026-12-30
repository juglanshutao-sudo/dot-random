from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert '4 条提示' in q.locator('#summary').inner_text();assert '符号不同' in q.locator('#warnings').inner_text()
 q.locator('#good').click();assert '1 组显式关闭' in q.locator('#summary').inner_text() and '长度不足' in q.locator('#warnings').inner_text()
 q.locator('#missing').click();assert 'EOF（隐式）' in q.locator('#blocks').inner_text()
 q.locator('#source').fill('');assert '0 组开启' in q.locator('#summary').inner_text()
 q.locator('#mixed').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);q.set_viewport_size({'width':320,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS mismatch, proper long fence, EOF, input clear, offline dual viewport');b.close()
