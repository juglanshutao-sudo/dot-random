import os,xml.etree.ElementTree as ET
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 x=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True);errs=[];x.on('pageerror',lambda e:errs.append(str(e)));x.goto((p/'index.html').as_uri());assert x.locator('#preview polygon').count()==16
 x.locator('#add').click();assert x.locator('#edit circle').count()==7;x.locator('#undo').click();assert x.locator('#edit circle').count()==6
 x.locator('#angle').fill('0.35');x.locator('#radius').fill('0.81');x.locator('#apply').click();assert x.evaluate('design.points[selected][0]')==.35
 pt=x.locator('#edit circle[data-point="0"]').bounding_box();e=x.locator('#edit').bounding_box();x.mouse.move(pt['x']+pt['width']/2,pt['y']+pt['height']/2);x.mouse.down();x.mouse.move(e['x']+e['width']*.5,e['y']+e['height']*.5,steps=3);x.mouse.up();assert x.evaluate('Math.abs(design.points[0][0]-.5)<.03')
 x.locator('#n').select_option('7');x.locator('#repeat').select_option('2');assert x.locator('#preview polygon').count()==56
 x.locator('#undo').click();assert x.locator('#repeat').input_value()=='1' and x.locator('#preview polygon').count()==14
 x.locator('#repeat').select_option('2');assert x.locator('#preview polygon').count()==56
 x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 with x.expect_download() as d:x.locator('#export').click()
 f=p/'evidence/print.svg';d.value.save_as(f);root=ET.parse(f).getroot();ns={'s':'http://www.w3.org/2000/svg'};assert len(root.findall('.//s:polygon',ns))==56 and root.attrib['viewBox']=='0 0 480 480'
 x.locator('#mirror').uncheck();assert x.locator('#preview polygon').count()==28
 x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True)
 assert not errs,errs;b.close();print('PASS point add/undo/coordinate/drag, D7 and C7 2x2, SVG parse, responsive viewport')
