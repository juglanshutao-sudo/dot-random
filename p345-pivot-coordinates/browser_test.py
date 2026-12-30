from playwright.sync_api import sync_playwright
from pathlib import Path
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':950});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 for vals in [(0,0,90,1,1,0,0),(50,50,35,1.2,.8,15,0),(-100,200,-153,2,.25,-80,80),(200,-100,270,.25,2,80,-80),(50,50,0,1,1,0,0)]:
  for i,v in zip(['ox','oy','deg','sx','sy','tx','ty'],vals):q.locator('#'+i).fill(str(v))
  q.locator('#run').click();assert '吻合' in q.locator('#status').inner_text(),q.locator('#output').inner_text()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':950});q.locator('#run').click();assert '吻合' in q.locator('#status').inner_text();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#sx').fill('0');q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS 5 native DOM marker/bbox cases incl external origin, non-uniform scaling and translation; offline dual widths');b.close()
