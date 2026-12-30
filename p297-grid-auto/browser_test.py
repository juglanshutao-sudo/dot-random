from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});errors=[];req=[];q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 for w,m,g,k in [(500,100,10,2),(320,100,10,3),(40,100,10,1),(1200,20,0,60),(1200,20,0,0),(500,100,10,8)]:
  for i,v in zip(['w','m','g','k'],[w,m,g,k]):q.locator('#'+i).fill(str(v))
  q.locator('#run').click();assert '吻合' in q.locator('#fill').inner_text() and '吻合' in q.locator('#fit').inner_text()
 for width in [1440,320]:
  q.set_viewport_size({'width':width,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path=str(root/'evidence'/('desktop.png' if width==1440 else 'mobile.png')),full_page=True)
 q.locator('#w').fill('');assert q.locator('#results').is_hidden();q.locator('#run').click();assert q.locator('#results').is_hidden()
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS six native CSS cases incl empty/overflow/large, both widths, stale and invalid');b.close()
