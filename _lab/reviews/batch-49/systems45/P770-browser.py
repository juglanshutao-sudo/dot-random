import os
from pathlib import Path
import math
from playwright.sync_api import sync_playwright
d=(Path(__file__).resolve().parents[4]/'p770-finite-line-electric-limits')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(1440,900),(320,800)]:
  page=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda e:requests.append(e.url));page.goto((d/'index.html').as_uri())
  page.locator('#rho').fill('1');page.locator('#rho').fill('2');assert page.locator('#metrics b').count()==0
  page.locator('#solve').click();m=[float(x) for x in page.locator('#metrics b').all_inner_texts()];assert abs(m[0]-2*math.asinh(.5))<1e-6 and abs(m[1]-1/math.sqrt(5))<1e-6 and m[2:]==[.5,1],m
  page.locator('#rho').fill('0');page.locator('#solve').click();assert page.locator('#metrics b').count()==0
  page.locator('#reset').click();assert page.locator('#metrics b').count()==4
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in requests)
  print(w,'PASS offline numeric rho2, stale, invalid, reset and viewport');page.close()
 b.close()
