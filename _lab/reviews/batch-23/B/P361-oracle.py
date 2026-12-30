import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import random,itertools
r=random.Random(76)
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':844});q.goto(Path('index.html').resolve().as_uri());err=[];q.on('pageerror',lambda e:err.append(str(e)))
  cases=list(itertools.product(['horizontal-tb','vertical-rl','vertical-lr'],['ltr','rtl'],range(12)))
  for mode,d,j in cases:
   if j==0:v=[0,0,-20,-20]
   elif j==1:v=[70,70,20,20]
   else:v=[r.randint(0,70),r.randint(0,70),r.randint(-20,20),r.randint(-20,20)]
   q.locator('#mode').select_option(mode);q.locator('#dir').select_option(d)
   for k,a in zip(['i','b','mi','mb'],v):q.locator('#'+k).fill(str(a))
   q.locator('#run').click();assert '吻合' in q.locator('#status').inner_text(),(mode,d,v,q.locator('#coords').inner_text())
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert not err
  q.close();print(w,'PASS 72 independent random and extreme native logical layout rectangles')
 b.close()
