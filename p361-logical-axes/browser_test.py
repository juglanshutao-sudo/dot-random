from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 for mode in ['horizontal-tb','vertical-rl','vertical-lr']:
  for d in ['ltr','rtl']:
   q.locator('#mode').select_option(mode);q.locator('#dir').select_option(d)
   for vals in [(20,30,5,6),(0,70,-20,20),(70,0,20,-20)]:
    for i,v in zip(['i','b','mi','mb'],vals):q.locator('#'+i).fill(str(v))
    q.locator('#run').click();assert '吻合' in q.locator('#status').inner_text(),q.locator('#coords').inner_text()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});q.locator('#run').click();assert '吻合' in q.locator('#status').inner_text();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#i').fill('');assert q.locator('#result').is_hidden();q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS 18 actual logical direction DOM rectangles incl signed margins, all 6 modes/directions, dual widths offline');b.close()
