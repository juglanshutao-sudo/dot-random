from pathlib import Path
import os,xml.etree.ElementTree as ET
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1200,'height':880},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((ROOT/'index.html').as_uri())
 assert page.evaluate('result.total>0&&result.lines.length===24')
 assert page.evaluate('pattern(cfg).svg===pattern(cfg).svg')
 assert page.evaluate('pattern({...cfg,seed:123}).svg!==pattern(cfg).svg')
 assert page.evaluate('extract([[0,1],[0,1]],.5).length===1&&extract([[0,1],[1,0]],.5).length===2')
 assert page.evaluate('result.field.flat().every(v=>Number.isFinite(v)&&v>=0&&v<=1)')
 assert page.evaluate('!result.svg.includes("NaN")')
 page.screenshot(path=str(ROOT/'evidence/desktop.png'),full_page=True)
 with page.expect_download() as d:page.locator('#exportSVG').click()
 d.value.save_as(ROOT/'evidence/contours.svg'); root=ET.parse(ROOT/'evidence/contours.svg').getroot();assert root.attrib['viewBox']=='0 0 800 680'
 with page.expect_download() as d:page.locator('#exportPNG').click()
 d.value.save_as(ROOT/'evidence/contours.png');im=Image.open(ROOT/'evidence/contours.png');assert im.size==(1600,1360) and len(im.getcolors(maxcolors=3000000))>16
 page.locator('#palette').select_option('night');page.wait_for_timeout(250);assert page.evaluate('cfg.palette')=='night'
 page.locator('#invert').check();page.wait_for_timeout(250);assert page.evaluate('cfg.invert')
 page.locator('#seed').fill('');page.wait_for_function("document.querySelector('#exportSVG').disabled && !document.querySelector('#paper').children.length")
 assert page.locator('#exportPNG').is_disabled() and '填写' in page.locator('#status').inner_text()
 page.locator('#seed').fill('0');page.wait_for_function("cfg.seed===0 && !document.querySelector('#exportSVG').disabled")
 page.locator('#seed').fill('1.5');page.wait_for_function("document.querySelector('#exportSVG').disabled")
 page.locator('#seed').fill('1027');page.wait_for_function("cfg.seed===1027 && !document.querySelector('#exportSVG').disabled")
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth===innerWidth');page.screenshot(path=str(ROOT/'evidence/mobile.png'),full_page=True)
 assert not errors,errors
 print('PASS deterministic seeded contours, simple/saddle cell checks, finite normalized field, actual valid SVG, actual 1600x1360 nonempty PNG, palette/invert, blank/fraction seed rejected and explicit zero accepted, 390px no overflow, pageerror=0')
 b.close()
