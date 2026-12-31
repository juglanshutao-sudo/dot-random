import os
from pathlib import Path
import math
from playwright.sync_api import sync_playwright
d=(Path(__file__).resolve().parents[4]/'p818-curved-beam-neutral-axis')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(1440,900),(320,800)]:
  page=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda e:requests.append(e.url));page.goto((d/'index.html').as_uri())
  page.locator('#ri').fill('1');page.locator('#z').fill('0');assert page.locator('#metrics b').count()==0
  page.locator('#solve').click();m=[float(x) for x in page.locator('#metrics b').all_inner_texts()];rn=1/math.log(2);e=1.5-rn
  assert all(abs(x-y)<1e-5 for x,y in zip(m,[(rn-1)/e,6,rn-1,e])),m
  page.locator('#ri').fill('0');page.locator('#solve').click();assert page.locator('#metrics b').count()==0
  page.locator('#reset').click();assert page.locator('#metrics b').count()==4
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in requests)
  print(w,'PASS offline inner stress numeric, stale invalid reset viewport');page.close()
 b.close()
