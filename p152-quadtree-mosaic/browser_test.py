import os
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1120,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri());x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 x.locator('#depth').select_option('0');x.locator('#auto').click();assert x.locator('#mosaic rect').count()==1;x.locator('#split').click();assert x.locator('#mosaic rect').count()==4;x.locator('#split').click();assert x.locator('#mosaic rect').count()==7;x.locator('#merge').click();assert x.locator('#mosaic rect').count()==4;x.locator('#undo').click();assert x.locator('#mosaic rect').count()==7
 x.locator('#threshold').fill('');x.locator('#auto').click();assert '保留' in x.locator('#message').inner_text() and x.locator('#mosaic rect').count()==7
 im=Image.new('RGBA',(32,16),(200,50,100,128));im.save(p/'evidence/local-test.png');x.locator('#file').set_input_files(str(p/'evidence/local-test.png'));x.wait_for_function("document.getElementById('sourceStatus').textContent.includes('local-test.png')");assert x.evaluate('data[0]===255 && data[1]===255 && data[2]===255');assert x.evaluate('data[(32*64+32)*3]<255')
 with x.expect_download() as dl:x.locator('#export').click()
 dl.value.save_as(p/'evidence/example.svg');r=ET.parse(p/'evidence/example.svg').getroot();rects=r.findall('{http://www.w3.org/2000/svg}rect');assert sum(int(i.attrib['width'])*int(i.attrib['height']) for i in rects)==4096
 x.locator('#kind').select_option('2');x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);x.set_viewport_size({'width':320,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');im=Image.new('RGB',(4,4),(20,40,60));long=p/'evidence'/('local-'+'a'*170+'.png');im.save(long);x.locator('#file').set_input_files(str(long));x.wait_for_function("document.getElementById('sourceStatus').textContent.includes('local-aaaa')");assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile-320.png'),full_page=True);long.unlink();assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS auto depth, recursive split/merge/undo, invalid threshold, real local transparent PNG, SVG coverage, mobile offline')
