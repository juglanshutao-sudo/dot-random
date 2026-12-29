from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import json,os
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':950},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((ROOT/'index.html').as_uri())
    page.locator('.tile').last.wait_for();assert page.locator('.tile').count()==3
    page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
    page.locator('.tile').nth(2).get_by_role('button',name='在原图查看').click();assert '竖版' in page.locator('.tile.active').inner_text()
    with page.expect_download() as d:page.locator('.tile').nth(2).get_by_role('button',name='导出 PNG').click()
    d.value.save_as(ROOT/'evidence/crop.png');im=Image.open(ROOT/'evidence/crop.png');assert im.size==(1080,1920);assert len(im.getcolors(maxcolors=10000000))>10
    with page.expect_download() as d:page.locator('#save').click()
    d.value.save_as(ROOT/'evidence/project.json');j=json.loads((ROOT/'evidence/project.json').read_text());assert j['selected']==2 and len(j['results'])==3
    page.locator('#image').set_input_files(ROOT/'evidence/crop.png');page.wait_for_function("document.querySelector('#source').textContent.includes('1080×1920')")
    page.locator('#load').set_input_files(ROOT/'evidence/project.json');page.wait_for_function("document.querySelector('#source').textContent.includes('1440×900')");assert '竖版' in page.locator('.tile.active').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True);assert not errors,errors
    print('Chromium end-to-end: 3 preset crops, actual 1080×1920 PNG verified via Pillow, local file open and JSON recipe reload, 390px no overflow; pageerror=0');b.close()
