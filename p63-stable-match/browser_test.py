from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,h,name in [(1280,900,'desktop'),(390,844,'mobile')]:
  p=b.new_page(viewport={'width':w,'height':h},offline=True);errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  p.goto(Path('index.html').resolve().as_uri());assert 'T1 → S1' in p.locator('#pairs').inner_text()
  p.locator('#side').select_option('R');assert 'T1 → S2' in p.locator('#pairs').inner_text()
  p.locator('#prev').click();assert '尚未结束' in p.locator('#status').inner_text();p.locator('#next').click();assert '稳定' in p.locator('#status').inner_text()
  p.locator('#L').fill('1 1\n2 1');assert p.locator('#pairs').inner_text()=='';p.locator('#run').click();assert p.locator('#error').inner_text()
  p.locator('#sample').click();p.locator('#check').click();assert '0 阻塞对' in p.locator('#checkResult').inner_text()
  p.locator('#R').fill('1 2\n2 1');p.locator('#check').click();assert '2 阻塞对' in p.locator('#checkResult').inner_text()
  p.locator('#gen').click();assert '0 个阻塞对' in p.locator('#status').inner_text()
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1') and not errs
  p.screenshot(path='evidence/'+name+'.png',full_page=True);p.close();print(name,'PASS')
 b.close()
