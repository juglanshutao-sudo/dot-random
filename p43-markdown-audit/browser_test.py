from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);page=browser.new_page(viewport={'width':1280,'height':900})
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
 assert page.locator('#count').inner_text()=='3';assert '引用缺少定义' in page.locator('#results').inner_text()
 page.locator('#clear').click();assert page.locator('#count').inner_text()=='2'
 with page.expect_download() as d:page.locator('#export').click()
 assert len(json.loads(Path(d.value.path()).read_text())['issues'])==2
 page.locator('#source').fill('# Demo\n[go](#demo)\n\n[hello][ok]\n[ok]: https://example.test');assert page.locator('#count').inner_text()=='0'
 page.reload();page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors,errors
 browser.close()
print('P43 Chromium: missing/unused/reference paths, clear inventory, JSON export, valid source, 390px layout PASS')
