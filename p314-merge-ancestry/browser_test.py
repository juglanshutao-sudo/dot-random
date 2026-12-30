from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
 assert q.locator('#bases').inner_text().endswith('A、B')
 q.locator('#fork').click();assert q.locator('#bases').inner_text().endswith('R')
 q.locator('#unrelated').click();assert q.locator('#bases').inner_text().endswith('无')
 q.locator('#graph').fill('A:B\nB:A');assert q.locator('#results').is_hidden();q.locator('#run').click();assert q.locator('#results').is_hidden()
 q.locator('#cross').click()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual browser multi-base, ordinary, unrelated, cycle, stale, offline both widths');b.close()
