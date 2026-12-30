from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 raw=b'\xef\xbb\xbf'+ '中 \r\n😀\t\nY\rZ '.encode()
 pg.locator('#file').set_input_files({'name':'fixture.txt','mimeType':'text/plain','buffer':raw});pg.wait_for_function("document.querySelector('#status').textContent.includes('fixture.txt')")
 assert pg.locator('#stats b').all_inner_texts()[:6]==['1','1','1','4','3','3']
 pg.locator('#run').click()
 with pg.expect_download() as i:pg.locator('#export').click()
 assert Path(i.value.path()).read_bytes()==raw.replace(b'\r\n',b'\n').replace(b'\r',b'\n')
 pg.locator('#mode').select_option('CRLF');assert pg.locator('#export').is_disabled()
 pg.locator('#file').set_input_files({'name':'bad.bin','mimeType':'application/octet-stream','buffer':b'\xff\xfe'});pg.wait_for_function("document.querySelector('#status').textContent.includes('UTF-8')");assert pg.locator('#run').is_disabled()
 pg.locator('#sample').click();pg.locator('#run').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS original bytes/BOM/trailing audit, binary download exact, invalid UTF8/stale, mobile/offline');b.close()
