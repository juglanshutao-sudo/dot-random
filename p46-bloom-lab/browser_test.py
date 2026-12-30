from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,h,name in [(1280,900,'desktop'),(390,844,'mobile')]:
  p=b.new_page(viewport={'width':w,'height':h},accept_downloads=True);errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  p.goto(Path('index.html').resolve().as_uri())
  assert '96 组' in p.locator('#summary').inner_text()
  p.locator('#check').click();assert '真实命中' in p.locator('#lookup').inner_text()
  p.locator('#key').fill('fresh-unique-query');p.locator('#insert').click();assert '真实命中' in p.locator('#lookup').inner_text()
  p.locator('#m').fill('');assert '参数已变更' in p.locator('#error').inner_text();assert p.locator('#metrics').inner_text()=='';p.locator('#run').click();assert '不能为空' in p.locator('#error').inner_text()
  p.locator('#reset').click();p.locator('#key').fill('in/7/0');p.locator('#check').click()
  with p.expect_download() as d:p.locator('#export').click()
  assert d.value.suggested_filename=='bloom-experiment.json'
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  assert not errs,errs
  p.screenshot(path='evidence/'+name+'.png',full_page=True);p.close();print(name,'PASS')
 b.close()
