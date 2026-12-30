import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
id=int(sys.argv[1])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto(Path('index.html').resolve().as_uri())
  def fill(k,v):q.locator('#'+k).fill(str(v))
  def click(k):q.locator('#'+k).click()
  if id==266:
   fill('list','\n'.join(['7'+'Z'*25]*100));click('sort');assert len(q.locator('#sorted').text_content().splitlines())==100
  elif id==267:
   fill('source','1e100 1e-100 '+' '.join(['-1e100','1e100']*1023));click('run');assert q.locator('#result').is_visible() and q.locator('#rows .row').count()==3
   for k in ['dec','bin','status']:assert q.locator('#'+k).evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  elif id==270:
   fill('n',40);fill('data','\n'.join(f'{i},{j}' for i in range(40) for j in range(i+1,40)));click('run');assert q.locator('#result').inner_text()
  elif id==271:
   fill('data',','.join(str(1000000-256+i) for i in range(256)));click('run');assert '256' in q.locator('#result').inner_text()
  elif id==272:
   fill('data','\n'.join('1,'+str(10**99+2*i+1) for i in range(20)));click('run');assert '最小非负解 1；周期 ' in q.locator('#result').inner_text() and len(q.locator('#result').text_content())>1800
   assert q.locator('#result').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith(('file:','blob:','data:','about:')) for x in req)
  print(id,w,'PASS max legal long data')
  q.close()
 b.close()
