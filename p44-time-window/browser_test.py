from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);page=browser.new_page(viewport={'width':1280,'height':900})
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
 assert page.locator('#total').inner_text()=='60'
 page.locator('#duration').fill('61');assert page.locator('#export').is_disabled();page.locator('#calc').click();assert page.locator('#fits').inner_text()=='0'
 page.locator('#dst').click();assert page.locator('#total').inner_text()=='120';assert page.locator('#fits').inner_text()=='1'
 text=page.locator('#windows').inner_text();assert 'GMT-4' in text and 'GMT-5' in text
 with page.expect_download() as d: page.locator('#export').click()
 result=json.loads(Path(d.value.path()).read_text());assert result['totalMinutes']==120 and result['windows'][0]['startUTC']=='2026-11-01 05:00Z'
 page.reload();page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors,errors
 browser.close()
print('P44 Chromium: UTC overlap, minimum duration, stale result clearing, DST fall duplicate hour, JSON export and narrow viewport PASS')
