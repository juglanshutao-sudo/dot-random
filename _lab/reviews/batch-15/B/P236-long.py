import os
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];req=[]
  q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url))
  q.goto(Path('index.html').resolve().as_uri());q.locator('#mode').select_option('decode')
  for s,expect in [('&#'+'9'*49997+';','�'),('x'*50000,'x'*50000)]:
   q.locator('#source').fill(s);q.locator('#run').click();assert q.locator('#output').text_content()==expect
   assert q.locator('#result').is_visible()
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   for k in ['output','warnings']:assert q.locator('#'+k).evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  assert not err and all(x.startswith(('file:','blob:','data:')) for x in req)
  q.close()
 b.close()
print('PASS maximum50000 units long numeric diagnostic and text output, 320/1440 no overflow')
