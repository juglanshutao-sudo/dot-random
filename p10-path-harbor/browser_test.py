from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':950},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((ROOT/'index.html').as_uri())
    assert page.locator('#reasons div').count()>=4
    page.locator('#swap').click();assert page.locator('#ops tr').count()==5
    page.locator('#experiment').click();assert '120' in page.locator('#experimentResult').inner_text()
    with page.expect_download() as d:page.locator('#exportExperiment').click()
    d.value.save_as(ROOT/'evidence/experiment.json');data=json.loads((ROOT/'evidence/experiment.json').read_text());assert data['invalid']==0 and data['opt']<data['baseline']
    page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
    with page.expect_download() as d:page.locator('#save').click()
    d.value.save_as(ROOT/'evidence/example.json');j=json.loads((ROOT/'evidence/example.json').read_text());assert len(j['ops'])==5
    page.locator('#mapping').fill('x\ta\ny\tA');page.locator('#plan').click();assert '目标冲突' in page.locator('#status').inner_text()
    page.locator('#load').set_input_files(ROOT/'evidence/example.json');page.wait_for_function("document.querySelector('#save').disabled===false");assert page.locator('#ops tr').count()==5
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True);assert not errors,errors
    print('Chromium end-to-end: sanitize, swap+chain 5 moves, collision denial, JSON export/reopen, 120-trial comparison actual download, 390px no overflow; pageerror=0',data['opt'],data['baseline']);b.close()
