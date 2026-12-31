import os
from pathlib import Path
import math
from playwright.sync_api import sync_playwright
d=(Path(__file__).resolve().parents[4]/'p787-euler-column-boundary-modes')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(1440,900),(320,800)]:
  page=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda e:requests.append(e.url));page.goto((d/'index.html').as_uri())
  for k,v in dict(type=1,x=.5).items():page.locator('#'+k).fill(str(v))
  assert page.locator('#metrics b').count()==0
  page.locator('#solve').click();m=[float(x) for x in page.locator('#metrics b').all_inner_texts()];assert abs(m[0]-math.pi**2)<1e-5 and m[1:]==[1,1,1],m
  page.locator('#type').fill('5');page.locator('#solve').click();assert page.locator('#metrics b').count()==0
  page.locator('#reset').click();assert page.locator('#metrics b').count()==4
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in requests)
  print(w,'PASS offline pinned-pinned known center mode, stale, invalid, reset and viewport');page.close()
 b.close()
