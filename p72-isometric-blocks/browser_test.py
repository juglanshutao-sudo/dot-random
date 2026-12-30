import os
from pathlib import Path
from xml.etree import ElementTree as ET
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];x.on('pageerror',lambda e:err.append(str(e)));x.goto((p/'index.html').as_uri());x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 x.locator('#blank').click();assert x.evaluate('blocks.length===0')
 x.locator('[data-i="0"]').click();assert x.evaluate('blocks.length===1')
 x.locator('#layer').select_option('1');x.locator('[data-color="2"]').click();x.locator('[data-i="0"]').click();assert x.evaluate('scene(blocks,r).length===5')
 x.locator('#rotate').click();assert x.evaluate('r===1')
 with x.expect_download() as dl:x.locator('#export').click()
 dl.value.save_as(p/'evidence/example.svg');root=ET.parse(p/'evidence/example.svg').getroot();assert len(root.findall('{http://www.w3.org/2000/svg}polygon'))==5
 x.locator('#erase').click();x.locator('[data-i="0"]').click();assert x.evaluate('blocks.length===1');x.locator('#undo').click();assert x.evaluate('blocks.length===2')
 x.locator('#sample').click();x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err,err;b.close()
 print('PASS placed/colored layers, occlusion, rotation, SVG geometry, erase/undo, mobile')
