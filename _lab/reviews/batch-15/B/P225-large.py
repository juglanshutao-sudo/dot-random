import os
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)))
  q.goto(Path('index.html').resolve().as_uri())
  for vals in [(0.99999999,10,30,1),(.1,0,30,8192),(.1,10,30,8192)]:
   for id,v in zip(['y0','r','T','N'],vals):q.locator('#'+id).fill(str(v))
   q.locator('#solve').click()
   assert q.locator('#result tr').count()==3
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  q.close()
 b.close()
print('PASS 6 extreme legal user paths')
