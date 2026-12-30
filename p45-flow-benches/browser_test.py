from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,h,name in [(1280,900,'desktop'),(390,844,'mobile')]:
  p=b.new_page(viewport={'width':w,'height':h},accept_downloads=True)
  errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  p.goto(Path('index.html').resolve().as_uri())
  assert '证书通过' in p.locator('#cert').inner_text()
  assert '108 组，108 组' in p.locator('#expstatus').inner_text()
  p.locator('#edges').fill('0 5 4');assert '输入已变更' in p.locator('#error').inner_text();assert p.locator('#cert').inner_text()=='';p.locator('#run').click();assert p.locator('#error').inner_text()
  p.locator('#sample').click();assert '证书通过' in p.locator('#cert').inner_text()
  p.locator('#n').fill('7');p.locator('#generate').click();assert '证书通过' in p.locator('#cert').inner_text()
  p.locator('#sample').click()
  p.locator('#experiment').click()
  with p.expect_download() as d:p.locator('#export').click()
  assert d.value.suggested_filename=='flow-experiment.json'
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  assert not errs, errs
  p.screenshot(path='evidence/'+name+'.png',full_page=True)
  p.close();print(name,'PASS')
 b.close()
