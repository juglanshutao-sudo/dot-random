from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w,h in [(320,844),(1440,900)]:
  q=b.new_page(offline=True,viewport={'width':w,'height':h})
  errors=[];requests=[]
  q.on('pageerror',lambda e:errors.append(str(e)))
  q.on('request',lambda r:requests.append(r.url))
  q.goto(Path('index.html').resolve().as_uri())
  for s,base in [('1152921504606846976','3'),('999999999999999999999999999999','2'),('-999999999999999999999999999999','2'),('1/97','2'),('1000000000000000000000','10')]:
   q.locator('#source').fill(s)
   q.locator('#base').fill(base)
   q.locator('#run').click()
   assert q.locator('#result').is_visible()
   size=q.evaluate('''() => {let s=document.querySelector('#status');return {doc:document.documentElement.scrollWidth,viewport:innerWidth,statusScroll:s.scrollWidth,statusClient:s.clientWidth}}''')
   print(w,s,base,size)
   assert size['doc']<=size['viewport'] and size['statusScroll']<=size['statusClient']+1
  assert not errors and all(x.startswith(('file:','blob:','data:')) for x in requests)
  q.close()
 b.close()
print('PASS five legal long-value cases × desktop/mobile, document and status width, no JS errors or external requests')
