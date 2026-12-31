import os
from pathlib import Path
import math
from playwright.sync_api import sync_playwright
d=(Path(__file__).resolve().parents[4]/'p771-periodic-rc-rectangle')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(1440,900),(320,800)]:
  page=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda e:requests.append(e.url));page.goto((d/'index.html').as_uri())
  for k,v in dict(period=2,d=.5,phase=.5).items():page.locator('#'+k).fill(str(v))
  assert page.locator('#metrics b').count()==0
  page.locator('#solve').click();m=[float(x) for x in page.locator('#metrics b').all_inner_texts()];hi=1/(1+math.exp(-1));lo=1-hi
  assert all(abs(a-b)<1e-6 for a,b in zip(m,[lo,hi,hi-lo,hi])),m
  page.locator('#d').fill('0');page.locator('#solve').click();assert page.locator('#metrics b').count()==0
  page.locator('#reset').click();assert page.locator('#metrics b').count()==4
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in requests)
  print(w,'PASS offline symmetric duty at switch, stale, invalid, reset and viewport');page.close()
 b.close()
