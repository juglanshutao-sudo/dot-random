import os
from pathlib import Path
import math
from playwright.sync_api import sync_playwright
d=(Path(__file__).resolve().parents[4]/'p739-rotating-loop-flux-phase')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(1440,900),(320,800)]:
  page=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda e:requests.append(e.url));page.goto((d/'index.html').as_uri())
  for k,v in dict(b=100,a=100,f=-1,theta=90).items():page.locator('#'+k).fill(str(v))
  assert page.locator('#metrics b').count()==0
  page.locator('#solve').click();m=[float(x) for x in page.locator('#metrics b').all_inner_texts()];assert abs(m[0])<1e-8 and abs(m[1]+2*math.pi)<1e-5 and abs(m[2]+2*math.pi)<1e-5 and abs(m[3]-2*math.pi)<1e-5,m
  page.locator('#theta').fill('361');page.locator('#solve').click();assert page.locator('#metrics b').count()==0
  page.locator('#reset').click();assert page.locator('#metrics b').count()==4
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in requests)
  print(w,'PASS offline negative rotation, stale, invalid, reset and viewport');page.close()
 b.close()
