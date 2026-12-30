from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,h,name in [(1280,900,'desktop'),(390,844,'mobile')]:
  p=b.new_page(viewport={'width':w,'height':h},accept_downloads=True);errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  p.goto(Path('index.html').resolve().as_uri())
  assert '220' in p.locator('#metrics').inner_text() and '160' in p.locator('#metrics').inner_text()
  assert '180 组，180 组' in p.locator('#summary').inner_text()
  p.locator('#capacity').fill('0');assert p.locator('#metrics').inner_text()=='';p.locator('#run').click();assert '0/0' in p.locator('#dplabel').inner_text()
  p.locator('#items').fill('0 8');p.locator('#run').click();assert p.locator('#err').inner_text()
  p.locator('#gen').click();assert '可行' in p.locator('#cert').inner_text()
  p.locator('#sample').click();assert '220' in p.locator('#metrics').inner_text()
  with p.expect_download() as d:p.locator('#export').click()
  assert d.value.suggested_filename=='knapsack-experiment.json'
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  assert not errs,errs
  p.screenshot(path='evidence/'+name+'.png',full_page=True);p.close();print(name,'PASS')
 b.close()
