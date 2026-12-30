from playwright.sync_api import sync_playwright
from pathlib import Path
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 for m in ['visible','hidden','clip']:
  for t in [0,10,80]:
   q.locator('#mode').select_option(m);q.locator('#top').fill(str(t));q.locator('#run').click()
   for sc in [0,100,310,340]:
    q.locator('#scroll').fill(str(sc));assert '吻合' in q.locator('#pos').inner_text(),(m,t,sc,q.locator('#pos').inner_text())
 q.locator('#mode').select_option('visible');q.locator('#top').fill('10');q.locator('#run').click();q.locator('#scroll').fill('100')
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 q.locator('#top').fill('');q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual 36 sticky scrolled DOM rectangles, hidden/clip/visible and boundary, offline dual widths');b.close()
