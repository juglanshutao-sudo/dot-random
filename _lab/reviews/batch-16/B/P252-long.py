from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];req=[]
  q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto(Path('index.html').resolve().as_uri())
  for md,num in [('[x]('+'a'*2000+')',1),('\n'.join(['[x]('+'b'*194+')']*500),500)]:
   q.locator('#doc').fill('root/x.md');q.locator('#manifest').fill('root/x.md');q.locator('#md').fill(md);q.locator('#run').click()
   assert q.locator('#rows .row').count()==num and q.locator('#export').is_enabled()
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert q.locator('#rows .row').evaluate_all('es=>es.every(e=>e.scrollWidth<=e.clientWidth+1)')
  assert not err and all(x.startswith(('file:','blob:','data:')) for x in req);q.close()
 b.close()
print('PASS 2000-character reference and max500 long records approaching100k input, dual widths no local/document overflow')
