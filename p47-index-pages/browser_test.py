from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,h,name in [(1280,900,'desktop'),(390,844,'mobile')]:
  p=b.new_page(viewport={'width':w,'height':h});errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  p.goto(Path('index.html').resolve().as_uri())
  assert '全部通过' in p.locator('#audit').inner_text()
  p.locator('#search').click();assert '找到 13' in p.locator('#result').inner_text()
  p.locator('#range').click();assert '5, 7, 9, 11, 13, 15, 18, 21' in p.locator('#result').inner_text()
  p.locator('#insert').click();assert '16' in p.locator('#leaf').inner_text()
  p.locator('#undo').click();assert '16' not in p.locator('#leaf').inner_text()
  p.locator('#order').select_option('3');p.locator('#empty').click();p.locator('#keys').fill('1 2 3 4 5 6 7 8 9 10 11 12');p.locator('#queue').click();p.locator('#next').click()
  assert '尚余 11 项' in p.locator('#pending').inner_text();p.locator('#all').click()
  assert '全部通过' in p.locator('#audit').inner_text()
  p.locator('#key').fill('');p.locator('#insert').click();assert p.locator('#error').inner_text()
  p.locator('#demo').click();p.locator('#range').click()
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  assert not errs,errs
  p.screenshot(path='evidence/'+name+'.png',full_page=True);p.close();print(name,'PASS')
 b.close()
