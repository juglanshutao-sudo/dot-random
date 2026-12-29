from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':950},accept_downloads=True)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((ROOT/'index.html').as_uri())
    assert page.locator('.issue').count()>=3
    page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
    page.locator('#clearFault').click();assert page.locator('.issue').count()==0
    with page.expect_download() as d:page.locator('#save').click()
    d.value.save_as(ROOT/'evidence/example.json');j=json.loads((ROOT/'evidence/example.json').read_text());assert not j['audit']['issues']
    page.locator('#expected').fill('A,X\nA,Y');page.locator('#run').click();assert '重复' in page.locator('#status').inner_text()
    page.locator('#load').set_input_files(ROOT/'evidence/example.json');page.wait_for_function("document.querySelector('#save').disabled===false");assert page.locator('.issue').count()==0
    page.locator('#example').click()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True);assert not errors,errors
    print('Chromium end-to-end: fault detection, clean example, actual JSON download and reopen, duplicate rejection, 390px no overflow; pageerror=0');b.close()
