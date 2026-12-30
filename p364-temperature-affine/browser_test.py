from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert q.locator('#K').inner_text()=='273.15'
 q.locator('#zero').click();assert q.locator('#K').inner_text()=='0'
 q.locator('#value').fill('-459.670000001');assert q.locator('#result').is_hidden();q.locator('#run').click();assert q.locator('#result').is_hidden()
 q.locator('#interval').click();assert q.locator('#C').inner_text()=='5'
 q.locator('#value').fill('1');q.locator('#run').click();assert q.locator('#C').inner_text()=='0.555555556' and '5/9' in q.locator('#cards').inner_text()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual exact zero near-underflow, Fahrenheit difference, rational repeating rounding, stale, two widths offline');b.close()
