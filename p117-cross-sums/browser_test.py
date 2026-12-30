import os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri())
 for j in range(4):
  x.locator('#level').select_option(str(j));sol=x.evaluate('enumerate(p)[0]')
  for i in range(len(sol)):
   x.locator('#hint').click();idx=x.locator('.selected').get_attribute('data-i');assert str(sol[idx]) in x.locator('#message').inner_text();x.locator(f'[data-v="{sol[idx]}"]').click()
   if j==3 and i==3:x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
  assert '完成' in x.locator('#status').inner_text();x.locator('#undo').click();assert '完成' not in x.locator('#status').inner_text()
 x.locator('#reset').click();x.locator('#level').select_option('0');ids=x.evaluate('p.ids');x.locator(f'[data-i="{ids[0]}"]').click();x.locator('[data-v="9"]').click();x.locator(f'[data-i="{ids[1]}"]').click();x.locator('[data-v="9"]').click();assert x.locator('.conflict').count()>0;x.locator('#hint').click();assert '无解' in x.locator('#message').inner_text()
 x.locator('#reset').click();x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS four unique sum solutions, duplicate rejection, undo, offline mobile')
