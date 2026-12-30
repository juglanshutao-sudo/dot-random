from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':950});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 for a,c in [(24,40),(-30,-12),(-40,25),(80,80),(-80,-80),(0,0),(80,-80)]:
  q.locator('#a').fill(str(a));q.locator('#b').fill(str(c));q.locator('#run').click()
  for i in ['collapse','directBfc','separate','border']:assert '吻合' in q.locator('#'+i).inner_text(),(a,c,i,q.locator('#'+i).inner_text())
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':950});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#a').fill('');assert q.locator('#results').is_hidden();q.locator('#run').click();assert q.locator('#results').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS 28 native box distances, negative overlap, positive/zero, BFC nuances, offline two widths');b.close()
