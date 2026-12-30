from playwright.sync_api import sync_playwright
from pathlib import Path
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});req=[];err=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((root/'index.html').as_uri())
 assert q.locator('#result').inner_text()=='FALSE'
 q.locator('#op').select_option('OR');q.locator('#b').select_option('1');assert q.locator('#result').inner_text()=='TRUE' and '保留' in q.locator('#where').inner_text()
 q.locator('#op').select_option('=');q.locator('#b').select_option('null');assert 'UNKNOWN' in q.locator('#result').inner_text() and '过滤' in q.locator('#where').inner_text()
 q.locator('#op').select_option('IS NULL');assert q.locator('#b').is_disabled() and q.locator('#result').inner_text()=='TRUE' and q.locator('#rows tr').count()==3
 q.locator('#op').select_option('AND');assert q.locator('#rows tr').count()==9
 for width in [1440,320]:
  q.set_viewport_size({'width':width,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(root/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True)
 assert not err and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS selected AND/OR/=, unary disabled B, WHERE, dual width and offline');b.close()
