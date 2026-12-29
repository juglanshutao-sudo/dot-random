from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
R=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/workspace/shared/dot-random-browser/chromium'),args=['--no-sandbox'])
 q=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True);errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.goto((R/'index.html').as_uri())
 assert q.locator('.wordDel').count()>0
 q.locator('#whitespace').check();assert '·' in q.locator('#rows').inner_text();q.screenshot(path=R/'evidence/desktop.png',full_page=True)
 old='A\nB  X\nA\n';new='A\nB X\nA';q.locator('#oldFile').set_input_files({'name':'old.txt','mimeType':'text/plain','buffer':old.encode()});q.locator('#newFile').set_input_files({'name':'new.txt','mimeType':'text/plain','buffer':new.encode()});q.wait_for_function("document.querySelector('#new').value==='A\\nB X\\nA'");assert q.locator('#save').is_disabled()
 q.locator('#run').click();assert q.locator('#save').is_enabled()
 with q.expect_download() as d:q.locator('#save').click()
 d.value.save_as(R/'evidence/diff.json');ops=json.loads((R/'evidence/diff.json').read_text())['result']['ops'];assert '\n'.join(x['value'] for x in ops if x['kind']!='insert')==old;assert '\n'.join(x['value'] for x in ops if x['kind']!='delete')==new
 with q.expect_download() as d:q.locator('#report').click()
 d.value.save_as(R/'evidence/report.txt');assert '- "B  X"' in (R/'evidence/report.txt').read_text()
 q.locator('#onlyChanges').check();assert q.locator('.r').count()==2
 q.locator('#newFile').set_input_files({'name':'bad.txt','mimeType':'text/plain','buffer':b'\xff\xfe'});q.wait_for_function("document.querySelector('#status').textContent.includes('encoded')||document.querySelector('#status').textContent.includes('valid')");assert q.locator('#new').input_value()==new
 q.locator('#demo').click();q.set_viewport_size({'width':390,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=R/'evidence/mobile.png',full_page=True)
 assert not errors,errors;print('PASS: actual UTF-8 local inputs, whitespace/repeat/terminal line replay, JSON and report download, reject malformed UTF8, 390px no overflow; page errors 0');b.close()
