from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert 'PNG' in pg.locator('#match').inner_text() and '差异' in pg.locator('#ext').inner_text();pg.locator('[data-k="short"]').click();assert 'PNG' in pg.locator('#partial').inner_text()
 pg.locator('#file').set_input_files({'name':'x.wav','mimeType':'application/octet-stream','buffer':b'RIFF'+b'\x00'*4+b'WAVE'+b'\x01'*100});pg.wait_for_function("document.querySelector('#match').textContent.includes('WAVE')")
 assert pg.locator('#bytes span').count()==64 and '112' in pg.locator('#meta').inner_text()
 pg.locator('#clear').click();assert pg.locator('#bytes span').count()==0
 pg.locator('[data-k="zip"]').click();assert 'ZIP 家族' in pg.locator('#match').inner_text()
 pg.locator('[data-k="png"]').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':320,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS mismatched extension, truncated, local read bounded64, clear, ZIP family, offline 1440/320');b.close()
