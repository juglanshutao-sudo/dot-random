import os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 x=b.new_page(viewport={'width':1160,'height':850});errs=[];x.on('pageerror',lambda e:errs.append(str(e)));x.goto((p/'index.html').as_uri())
 for i in range(6):
  x.locator('#level').select_option(str(i));path=x.evaluate('shortest(maps[lv],state)')
  for j,d in enumerate(path):
   x.locator(f'[data-dir="{d}"]').click()
   if i==0 and j==0:
    x.locator('#undo').click();assert x.locator('#moves').inner_text()=='0';x.locator(f'[data-dir="{d}"]').click()
    x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
  assert '抵达出口' in x.locator('#msg').inner_text(),i
  assert x.locator('#moves').inner_text()==str(len(path))
 x.locator('#level').select_option('5');x.set_viewport_size({'width':390,'height':844});x.locator('#hint').click();assert '建议下一倾' in x.locator('#msg').inner_text();assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True)
 assert not errs,errs;b.close();print('PASS six levels all solved by real direction buttons, undo, hint, mobile overflow')
