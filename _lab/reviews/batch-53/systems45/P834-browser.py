import os
from pathlib import Path
from playwright.sync_api import sync_playwright
d=(Path(__file__).resolve().parents[4]/'p834-open-thinwall-torsion')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(1440,900),(320,800)]:
  page=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda e:requests.append(e.url));page.goto((d/'index.html').as_uri())
  page.locator('#h').fill('1');page.locator('#t').fill('.01');assert page.locator('#metrics b').count()==0
  page.locator('#solve').click();m=[float(x) for x in page.locator('#metrics b').all_inner_texts()];assert all(abs(a-b)<=max(1e-10,1e-4*abs(b)) for a,b in zip(m,[4e-6/3,.01,7500,7500])),m
  page.locator('#t').fill('0');page.locator('#solve').click();assert page.locator('#metrics b').count()==0
  page.locator('#reset').click();assert page.locator('#metrics b').count()==4
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in requests)
  print(w,'PASS offline thin-wall square numeric, stale invalid reset viewport');page.close()
 b.close()
