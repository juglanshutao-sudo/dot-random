import os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri())
 for j in range(4):
  x.locator('#level').select_option(str(j));n=x.evaluate('solve(p)[0].reduce((s,v)=>s+v,0)')
  for k in range(n):
   x.locator('#hint').click();ids=x.locator('.suggest').evaluate_all('(a)=>a.map(e=>e.dataset.i)');assert len(ids)==2
   for i in ids:x.locator(f'[data-i="{i}"]').click()
   if j==2 and k==3:x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
  assert '完成' in x.locator('#status').inner_text();x.locator('#undo').click();assert '完成' not in x.locator('#status').inner_text()
 x.locator('#level').select_option('0');sol=x.evaluate('solve(p)[0]');k=next(i for i,n in enumerate(sol) if n==1);u,v=x.evaluate(f'p.edges[{k}]');x.locator(f'[data-i="{u}"]').click();x.locator(f'[data-i="{v}"]').click();assert x.evaluate(f'a[{k}]')==1;x.locator('#remove').click();x.locator(f'[data-i="{u}"]').click();x.locator(f'[data-i="{v}"]').click();assert x.evaluate(f'a[{k}]')==0;x.locator('#undo').click();assert x.evaluate(f'a[{k}]')==1;x.locator('#reset').click();x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS four unique bridge networks, undo, mobile offline')
