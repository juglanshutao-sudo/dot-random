from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os,csv
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':950},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((ROOT/'index.html').as_uri())
    assert page.locator('.physical').count()==8
    page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
    page.locator('#jobs').fill('A|3|1-2|single\nB|4|3,2|flow');page.locator('#run').click();assert page.locator('.physical').count()==3
    with page.expect_download() as d:page.locator('#csv').click()
    d.value.save_as(ROOT/'evidence/source-map.csv');r=list(csv.DictReader((ROOT/'evidence/source-map.csv').open(encoding='utf-8-sig')));assert len(r)==6 and r[-1]['source_pdf_page']=='2'
    with page.expect_download() as d:page.locator('#save').click()
    d.value.save_as(ROOT/'evidence/example.json');assert json.loads((ROOT/'evidence/example.json').read_text())['result']['blanks']==2
    page.locator('#jobs').fill('A|3|0,4|flow');page.locator('#run').click();assert '越界' in page.locator('#status').inner_text()
    page.locator('#load').set_input_files(ROOT/'evidence/example.json');page.wait_for_function("document.querySelector('#save').disabled===false");assert page.locator('.physical').count()==3
    page.locator('#example').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True);assert not errors,errors
    page.emulate_media(media='print');page.pdf(path=ROOT/'evidence/workorder.pdf',format='A4');assert (ROOT/'evidence/workorder.pdf').stat().st_size>1000
    print('Chromium end-to-end: demo 8 sheets, single+flow 3 sheets, source map CSV verified, bounds reject, JSON reopen, 390px no overflow, print PDF; pageerror=0');b.close()
