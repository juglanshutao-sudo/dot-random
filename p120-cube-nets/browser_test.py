import os
from pathlib import Path
from xml.etree import ElementTree as ET
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri());assert x.locator('#gallery button').count()==35
 x.locator('#filter').select_option('valid');assert x.locator('#gallery button').count()==11 and x.locator('#export').is_enabled();x.locator('#gallery button').last.click();x.locator('#size').fill('30');x.locator('#update').click()
 with x.expect_download() as dl:x.locator('#export').click()
 dl.value.save_as(p/'evidence/example-net.svg');r=ET.parse(p/'evidence/example-net.svg').getroot();lines=r.findall('{http://www.w3.org/2000/svg}line');assert len(lines)==19 and len([l for l in lines if 'stroke-dasharray' in l.attrib])==5;assert r.attrib['width'].endswith('mm')
 x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True);x.locator('#size').fill('');x.locator('#update').click();assert '仍用 30' in x.locator('#message').inner_text()
 x.locator('#filter').select_option('invalid');assert x.locator('#gallery button').count()==24 and x.locator('#export').is_disabled()
 x.locator('#filter').select_option('valid');x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS 35/11/24 counts, physical SVG 5 fold/14 cut lines, invalid export disabled, mobile offline')
