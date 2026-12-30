import os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 x=b.new_page(viewport={'width':1120,'height':900});errs=[];x.on('pageerror',lambda e:errs.append(str(e)));x.goto((p/'index.html').as_uri())
 for i in range(4):
  x.locator('#level').select_option(str(i));assert x.locator('.given').count()>0
  n=int(x.locator('#remaining').inner_text())
  for k in range(n):
   x.locator('#hint').click()
   if i==0 and k==3:x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
  assert x.locator('#status').inner_text()=='已完成'
  x.locator('#undo').click();assert x.locator('#remaining').inner_text()=='1';x.locator('#hint').click();assert x.locator('#status').inner_text()=='已完成'
 x.locator('#level').select_option('3');x.set_viewport_size({'width':390,'height':844});x.locator('[data-mode="1"]').click();t=x.locator('.tile:not(.given)').first;t.click();assert 't1' in t.get_attribute('class');assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True)
 assert not errs,errs;b.close();print('PASS all four unique levels, fixed cells, undo, touch modes and phone layout')
