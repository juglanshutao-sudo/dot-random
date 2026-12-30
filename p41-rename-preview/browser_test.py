from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
  page=browser.new_page(viewport={'width':1280,'height':900}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto((root/'index.html').as_uri())
  assert page.locator('#review').inner_text()=='2'
  page.locator('#add').click();assert '讲义-lecture-01.pdf' in page.locator('#rows').inner_text()
  assert page.locator('#ready').inner_text()=='1'
  page.locator('#undo').click();assert page.locator('#review').inner_text()=='2'
  page.locator('#mode').select_option('posix');assert page.locator('#review').inner_text()=='0'
  page.locator('#add').click()
  with page.expect_download() as d: page.locator('#export').click()
  assert json.loads(Path(d.value.path()).read_text())['rows'][0]['to']=='讲义-lecture-01.pdf'
  page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
  page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
  assert not errors, errors
  browser.close()
print('P41 browser: literal rename, undo, collision model, JSON download, 390px layout PASS')
