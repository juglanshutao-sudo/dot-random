from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);page=browser.new_page(viewport={'width':1280,'height':900})
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
 assert page.locator('#count').inner_text()=='3' and page.locator('#warncount').inner_text()=='1'
 assert '00:00:02,500' in page.locator('#output').input_value()
 page.locator('#delta').fill('-2500');assert page.locator('#export').is_disabled()
 page.locator('#delta').fill('100');raw=b'\xef\xbb\xbf1\r\n00:00:02,000 --> 00:00:03,000  \r\nprivate fictional example\r\n'
 page.locator('#file').set_input_files({'name':'demo.srt','mimeType':'text/plain','buffer':raw})
 page.wait_for_function("document.querySelector('#count').textContent==='1'")
 with page.expect_download() as d: page.locator('#export').click()
 assert Path(d.value.path()).read_bytes()==raw.replace(b'02,000',b'02,100').replace(b'03,000',b'03,100')
 page.reload();page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors,errors
 browser.close()
print('P42 Chrome: parse and overlap, reject clipping, imported CRLF/BOM preserved in actual download, narrow screen PASS')
