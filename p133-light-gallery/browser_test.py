import os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri())
 for j in range(4):
  x.locator('#level').select_option(str(j));n=x.evaluate('solve(p)[0].length')
  for k in range(n):
   x.locator('#hint').click();assert x.locator('.suggest').count()==1;x.locator('.suggest').click()
   if j==3 and k==2:x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
  assert '完成' in x.locator('#status').inner_text();x.locator('#undo').click();assert '完成' not in x.locator('#status').inner_text()
 x.locator('#reset').click();ids=x.evaluate('p.ids.filter(i=>p.ray[i].length>1).slice(0,1).flatMap(i=>[i,p.ray[i][1]])')
 for i in ids:x.locator(f'[data-i="{i}"]').click()
 assert x.locator('.conflict').count()>0;x.locator('#hint').click();assert '无法' in x.locator('#message').inner_text();x.locator('#reset').click()
 x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS four unique Akari levels, conflicting lights, undo, offline mobile')
