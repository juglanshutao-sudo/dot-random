from pathlib import Path
from playwright.sync_api import sync_playwright
import os,csv
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1280,'height':900});errors=[];x.on('pageerror',lambda e:errors.append(str(e)));x.goto((root/'index.html').as_uri())
 assert x.locator('tr.conflict').count()==2 and x.locator('tr.changed td').nth(3).inner_text()=='2'
 x.locator('#filter').select_option('conflict');assert x.locator('#rows tr').count()==2
 with x.expect_download() as d:x.locator('#download').click()
 r=list(csv.DictReader(Path(d.value.path()).read_text().splitlines()));assert len(r)==5 and r[1]['delta']==''
 x.locator('#b').fill('part,qty,unit,spec\nQ,,ea,foo');assert x.locator('#download').is_disabled();x.locator('#action').click();assert x.locator('#download').is_disabled()
 x.reload();x.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth<=innerWidth');x.screenshot(path=str(root/'evidence/mobile.png'),full_page=True);assert not errors,errors;b.close()
print('P57 Chromium: groups, conflict filter, full CSV download, invalid quantity and stale clearing, 390px PASS')
