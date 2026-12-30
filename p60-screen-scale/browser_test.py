from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1280,'height':920});errors=[];x.on('pageerror',lambda e:errors.append(str(e)));x.goto((root/'index.html').as_uri())
 assert '163.18 / 163.18' in x.locator('#stats').inner_text() and '2560 × 1440' in x.locator('#stats').inner_text()
 x.locator('#sample').click();assert '217.57 / 217.57' in x.locator('#stats').inner_text()
 x.locator('#mode').select_option('size');x.locator('#cmW').fill('50.8');x.locator('#cmH').fill('25.4');assert '横纵 PPI 差异' in x.locator('#message').inner_text()
 x.locator('#mode').select_option('ratio');x.locator('#ra').fill('3');x.locator('#rb').fill('4');x.locator('#diag').fill('10');x.locator('#ppi').fill('100')
 assert '600 × 800 px' in x.locator('#stats').inner_text()
 with x.expect_download() as d:x.locator('#export').click()
 r=json.loads(Path(d.value.path()).read_text());assert r['estimate'] and r['w']==600 and r['h']==800
 x.locator('#ppi').fill('');assert x.locator('#export').is_disabled()
 x.reload();x.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth<=innerWidth');x.screenshot(path=str(root/'evidence/mobile.png'),full_page=True);assert not errors,errors;b.close()
print('P60 Chromium: 4K PPI, 5K sample, non-square warning, ratio inverse, JSON download, blank and narrow-screen PASS')
