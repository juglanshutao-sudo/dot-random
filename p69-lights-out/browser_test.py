import os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':840});errs=[];x.on('pageerror',lambda e:errs.append(str(e)));x.goto((p/'index.html').as_uri())
 for i in range(4):
  x.locator('#level').select_option(str(i));k=x.evaluate('solve(b,n).moves.length')
  if i==1:x.locator('#hint').click();x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
  for _ in range(k):x.locator('#hint').click();x.locator('.hint').click()
  assert '全灭' in x.locator('#status').inner_text();x.locator('#undo').click();assert x.evaluate('b.some(Boolean)')
 x.locator('#reset').click();x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not errs,errs;b.close()
 print('PASS all four exact routes, undo, reset, mobile')
