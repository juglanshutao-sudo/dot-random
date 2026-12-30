from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1280,'height':940});errors=[];x.on('pageerror',lambda e:errors.append(str(e)));x.goto((root/'index.html').as_uri())
 assert x.locator('#earned').inner_text()=='3' and x.locator('#projected').inner_text()=='5' and x.locator('#rows tr.bad').count()==3
 x.locator('#source').fill('A|甲|1|-|1');x.locator('#target').fill('999');x.locator('#sample').click();assert x.locator('#remaining').inner_text()=='0' and '可行' in x.locator('#message').inner_text()
 with x.expect_download() as d:x.locator('#export').click()
 r=json.loads(Path(d.value.path()).read_text());assert r['planValid'] and r['projected']==1300
 x.locator('#cap').fill('2');assert x.locator('#export').is_disabled();x.locator('#calc').click();assert x.locator('.line.over').count()==2
 x.locator('#source').fill('A|甲|1|B|0\nB|乙|1|A|0');x.locator('#calc').click();assert x.locator('#rows tr.bad').count()==2
 x.reload();x.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth<=innerWidth');x.screenshot(path=str(root/'evidence/mobile.png'),full_page=True);assert not errors,errors;b.close()
print('P59 Chromium: transitive prerequisites, feasible sample, cap, cycle, JSON download, stale cleared, mobile PASS')
