from playwright.sync_api import sync_playwright
from pathlib import Path
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});req=[];err=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert q.locator('#mode').inner_text()=='760 / rwxrw----'
 q.locator('#initial').fill('777');q.locator('#source').fill('u=rw,g=r,o=');assert q.locator('#result').is_hidden();q.locator('#run').click();assert q.locator('#mode').inner_text().startswith('640')
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#source').fill('u+s');q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS browser sequential bits and clearing, unsupported rejected, offline dual widths');b.close()
