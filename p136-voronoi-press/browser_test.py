import os
from pathlib import Path
from xml.etree import ElementTree as ET
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri());assert x.locator('#board polygon').count()==10
 x.locator('#add').click();box=x.locator('#board').bounding_box();x.mouse.click(box['x']+box['width']*.45,box['y']+box['height']*.3);assert x.locator('#board polygon').count()==11
 x.locator('#select').click();site=x.locator('[data-site="10"]').bounding_box();x.mouse.move(site['x']+site['width']/2,site['y']+site['height']/2);x.mouse.down();x.mouse.move(site['x']+site['width']/2+30,site['y']+site['height']/2+20);x.mouse.up();assert x.evaluate('Math.abs(sites[10][0]-288)>10')
 x.locator('#x').fill('');x.locator('#apply').click();assert '无效' in x.locator('#status').inner_text();x.locator('#x').fill('320');x.locator('#y').fill('180');x.locator('#apply').click();assert x.evaluate('sites[10][0]===320&&sites[10][1]===180')
 x.locator('#palette').select_option('1');x.locator('#show').uncheck()
 with x.expect_download() as dl:x.locator('#export').click()
 dl.value.save_as(p/'evidence/example.svg');r=ET.parse(p/'evidence/example.svg').getroot();ns='{http://www.w3.org/2000/svg}';assert len(r.findall(ns+'polygon'))==11 and len(r.findall(ns+'circle'))==0
 assert abs(x.evaluate('cells(sites).reduce((s,v)=>s+area(v),0)')-640*420)<1e-5
 x.locator('#show').check();x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True);x.locator('#delete').click();assert x.locator('#board polygon').count()==10;x.locator('#undo').click();assert x.locator('#board polygon').count()==11
 x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS add, drag, numeric input, empty rejection, color, SVG polygons no hidden sites, area, delete/undo, mobile offline')
