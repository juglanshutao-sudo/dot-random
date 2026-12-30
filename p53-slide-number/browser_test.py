import os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/workspace/shared/dot-random-browser/chromium'),args=['--no-sandbox'])
 x=b.new_page(viewport={'width':1120,'height':900});errs=[];x.on('pageerror',lambda e:errs.append(str(e)));x.goto((p/'index.html').as_uri())
 x.locator('#hint').click();assert x.locator('.suggest').count()==1;x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 route=x.evaluate('shortest3(board)')
 for j in route:x.locator(f'[data-i="{j}"]').click()
 assert '完成' in x.locator('#message').inner_text()
 x.locator('#undo').click();assert x.evaluate('!solved(board)')
 for level in [1,2]:
  x.locator('#level').select_option(str(level));n=level+3;assert x.locator('.tile').count()==n*n-1
  assert x.locator('#parity').inner_text()=='可解'
  route=x.evaluate('reverse')
  for j in route:
   x.locator('#hint').click();assert x.locator('.suggest').get_attribute('data-i')==str(j);x.locator('.suggest').click()
  assert '完成' in x.locator('#message').inner_text()
 x.locator('#level').select_option('1');x.locator('#boardInput').fill('2,1,'+','.join(map(str,range(3,16)))+',0');x.locator('#check').click();assert '不可解' in x.locator('#importMsg').inner_text();assert x.locator('#import').is_disabled()
 x.locator('#boardInput').fill(','.join(map(str,range(1,14)))+',0,14,15');x.locator('#check').click();assert x.locator('#import').is_enabled();x.locator('#import').click();assert x.locator('#hint').is_disabled()
 x.locator('#level').select_option('2');x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True)
 assert not errs,errs;b.close();print('PASS 3x3 shortest, 4/5 reversible route, odd swap parity rejected, import, mobile layout')
