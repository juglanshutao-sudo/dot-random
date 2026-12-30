import os,json
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri());x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 x.locator('#empty').click();x.locator('[data-color="1"]').click();box=x.locator('#work').bounding_box()
 x.mouse.move(box['x']+box['width']*.03125,box['y']+box['height']*.03125);x.mouse.down();x.mouse.move(box['x']+box['width']*.96875,box['y']+box['height']*.03125);x.mouse.up()
 assert x.evaluate('frames[0].pixels.slice(0,16).every(v=>v===1)')
 x.locator('#duration').fill('100');x.locator('#apply').click();x.locator('#duplicate').click();x.locator('#duration').fill('250');x.locator('#apply').click();assert x.evaluate('frames.length===2&&frames[0].ms===100&&frames[1].ms===250')
 x.locator('#duration').fill('');x.locator('#apply').click();assert '未改变' in x.locator('#status').inner_text()
 x.locator('#erase').click();x.locator('#work').click(position={'x':box['width']*.03125,'y':box['height']*.03125});assert x.evaluate('frames[0].pixels[0]===1&&frames[1].pixels[0]===-1')
 x.locator('#play').click();x.wait_for_function('previewIndex===0');x.wait_for_function('previewIndex===1');x.locator('#stop').click()
 with x.expect_download() as dl:x.locator('#sheet').click()
 dl.value.save_as(p/'evidence/sample-sheet.png');im=Image.open(p/'evidence/sample-sheet.png').convert('RGBA');assert im.size==(32,16);assert im.getpixel((0,0))==(233,126,105,255) and im.getpixel((16,0))[3]==0
 with x.expect_download() as dl:x.locator('#json').click()
 dl.value.save_as(p/'evidence/sample-timing.json');assert json.loads((p/'evidence/sample-timing.json').read_text())['totalMs']==350
 x.locator('#remove').click();assert x.evaluate('frames.length===1');x.locator('#undo').click();assert x.evaluate('frames.length===2')
 x.locator('#sample').click();x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS draw/drag, duplicate, duration, erase, play loop, sheet PNG/JSON, undo, mobile offline')
