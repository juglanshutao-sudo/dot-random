from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':950});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 assert '唯一候选 逗号' in pg.locator('#status').inner_text() and 'CRLF 2' in pg.locator('#detail').inner_text()
 pg.locator('#ambig').click();assert '多个一致候选' in pg.locator('#status').inner_text() and pg.locator('#rows tr').count()==0
 pg.locator('#delimiter').select_option(';');assert pg.locator('#rows tr').count()==2 and pg.locator('#rows td').first.inner_text()=='a,b'
 pg.locator('#file').set_input_files({'name':'sample.csv','mimeType':'text/csv','buffer':b'a,b\r\n"x\r\ny",z\r\n'});pg.wait_for_function("document.querySelector('#origin').textContent.includes('sample.csv')");pg.locator('#delimiter').select_option(',');assert 'CRLF 2' in pg.locator('#detail').inner_text() and pg.locator('#rows tr').count()==2
 pg.locator('#source').fill('a,"x');pg.locator('#run').click();assert '引号未闭合' in pg.locator('#detail').inner_text()
 pg.locator('#reset').click();pg.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);pg.set_viewport_size({'width':320,'height':844});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req);print('PASS quoted multiline, ambiguity/manual, raw file CRLF, malformed, 1440/320 offline');b.close()
