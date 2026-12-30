import os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 x=b.new_page(viewport={'width':1160,'height':900});errs=[];x.on('pageerror',lambda e:errs.append(str(e)));x.goto((p/'index.html').as_uri())
 assert x.locator('.tile').count()==25
 x.locator('[data-r="4"][data-c="2"]').click();assert x.locator('[data-r="4"][data-c="2"]').get_attribute('class')=='tile t1'
 x.locator('#undo').click();assert x.locator('[data-r="4"][data-c="2"]').get_attribute('class')=='tile t-1'
 for _ in range(5):x.locator('#hint').click()
 x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 for i in range(5):
  x.locator('#level').select_option(str(i));n=x.locator('.tile').count()
  for _ in range(n):x.locator('#hint').click()
  assert x.locator('#status').inner_text()=='已完成'
 x.locator('#level').select_option('3');x.set_viewport_size({'width':390,'height':844});x.locator('[data-mode="0"]').click();x.locator('[data-r="1"][data-c="0"]').click();assert x.locator('[data-r="1"][data-c="0"]').inner_text()=='×'
 assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True)
 assert not errs,errs;b.close();print('PASS all 5 levels fully complete by UI hints; undo, mark modes, desktop and mobile viewport')
