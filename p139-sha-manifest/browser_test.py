from pathlib import Path
import os,hashlib
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 pg.locator('#files').set_input_files([{'name':'abc.txt','mimeType':'text/plain','buffer':b'abc'},{'name':'bin.dat','mimeType':'application/octet-stream','buffer':b'\x00\xff\x0a'}])
 pg.locator('#generate').click();pg.wait_for_function("document.querySelector('#status').textContent.includes('已生成')")
 expected=hashlib.sha256(b'abc').hexdigest()+' *abc.txt\n'+hashlib.sha256(b'\x00\xff\x0a').hexdigest()+' *bin.dat\n'
 assert pg.locator('#manifest').input_value()==expected
 with pg.expect_download() as i:pg.locator('#export').click()
 assert Path(i.value.path()).read_text()==expected
 pg.locator('#manifest').fill(hashlib.sha256(b'abc').hexdigest()+' *abc.txt\n'+'0'*64+' *missing.txt\n');pg.locator('#verify').click();pg.wait_for_function("document.querySelector('#status').textContent.includes('比较完成')");assert '缺文件' in pg.locator('#rows').inner_text() and '额外文件' in pg.locator('#rows').inner_text()
 pg.locator('#manifest').fill('0'*64+' *abc.txt\n');pg.locator('#verify').click();pg.wait_for_function("document.querySelector('#status').textContent.includes('比较完成')");assert '不匹配' in pg.locator('#rows').inner_text()
 pg.locator('#sample').click();pg.wait_for_function("document.querySelector('#status').textContent.includes('已生成')");pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS synthetic binary file upload input, native WebCrypto/Python SHA256 oracle, match/mismatch/missing/extra, manifest, mobile/offline');b.close()
