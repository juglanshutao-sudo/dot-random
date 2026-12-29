from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
R=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/workspace/shared/dot-random-browser/chromium'),args=['--no-sandbox'])
 q=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True);errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.goto((R/'index.html').as_uri())
 assert q.locator('.result').count()==7 and q.locator('.result.bad').count()==3
 q.screenshot(path=R/'evidence/desktop.png',full_page=True)
 q.locator('#eqs').fill('((m^8)^8)^2=((m^-8)^8)^2\nJ=kg*m^2/s^2');assert q.locator('#save').is_disabled();q.locator('#run').click()
 assert q.locator('.result.bad').count()==1 and '^256' in q.locator('.result.bad').inner_text()
 with q.expect_download() as d:q.locator('#save').click()
 d.value.save_as(R/'evidence/result.json');j=json.loads((R/'evidence/result.json').read_text());assert j['records'][0]['result']['diff'][1]==256 and j['records'][1]['result']['equal']
 q.locator('#vars').fill('kg=m');q.locator('#run').click();assert q.locator('#save').is_disabled()
 q.locator('#load').set_input_files(R/'evidence/result.json');q.wait_for_function("document.querySelector('#save').disabled===false")
 q.locator('#demo').click();q.set_viewport_size({'width':390,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=R/'evidence/mobile.png',full_page=True)
 assert not errors,errors;print('PASS: 7-line checks, mismatch+256 relative exponent, JSON download/reopen, reserved name error/stale guard, 390px no overflow; page errors 0');b.close()
