import os
from pathlib import Path
from playwright.sync_api import sync_playwright
d=(Path(__file__).resolve().parents[4]/'p802-simple-beam-influence-lines')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(1440,900),(320,800)]:
  page=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda e:requests.append(e.url));page.goto((d/'index.html').as_uri())
  for k,v in dict(c=.5,x=.25).items():page.locator('#'+k).fill(str(v))
  assert page.locator('#metrics b').count()==0
  page.locator('#solve').click();m=[float(x) for x in page.locator('#metrics b').all_inner_texts()];assert m==[.75,.25,.125,-.25],m
  page.locator('#x').fill('.5');page.locator('#solve').click();m=page.locator('#metrics b').all_inner_texts();assert m[-1]=='不定义' and float(m[2])==.25,m
  page.locator('#x').fill('1.1');page.locator('#solve').click();assert page.locator('#metrics b').count()==0
  page.locator('#reset').click();assert page.locator('#metrics b').count()==4
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in requests)
  print(w,'PASS offline load crossing and undefined shear, stale invalid reset viewport');page.close()
 b.close()
