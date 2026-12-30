from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 page.on('pageerror',lambda e:errs.append(str(e)));page.on('request',lambda r:req.append(r.url));page.goto((root/'index.html').as_uri())
 assert page.locator('#rows tr').count()==5 and page.locator('#rows').inner_text().count('冲突')==3
 with page.expect_download() as i:page.locator('#export').click()
 assert '10.0000/dot.a' in Path(i.value.path()).read_text()
 page.locator('#bib').fill('@article{x,\n title=foo\n}');assert page.locator('#export').is_disabled();page.locator('#run').click();assert '第 2 行' in page.locator('#status').inner_text()
 page.locator('#bib').fill('@article{x,\n title={<img src=bad>},\n doi={10.1234/a}\n}');page.locator('#run').click();assert page.locator('#rows tr').count()==1
 page.locator('#reset').click();page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(x.startswith(('file:','blob:','data:')) for x in req)
 print('PASS duplicate/conflict + CSV + malformed + stale + safe text + mobile + offline');b.close()
