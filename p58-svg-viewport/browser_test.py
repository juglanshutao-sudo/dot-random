from pathlib import Path
from playwright.sync_api import sync_playwright
import os,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1280,'height':900});errors=[];x.on('pageerror',lambda e:errors.append(str(e)));x.goto((root/'index.html').as_uri())
 # Compare nested SVG native mapping against independent scalar geometry relative to outer coordinates.
 def point():return x.evaluate('''()=>{let a=document.querySelector('#outer'),m=document.querySelector('#marker'),t=new DOMPoint(+m.getAttribute('cx'),+m.getAttribute('cy')).matrixTransform(m.getScreenCTM()).matrixTransform(a.getScreenCTM().inverse());return [t.x,t.y]}''')
 assert all(abs(a-b)<1e-4 for a,b in zip(point(),[100,50]))
 x.locator('#mode').select_option('slice');x.locator('#px').fill('25');x.locator('#py').fill('25');assert all(abs(a-b)<1e-4 for a,b in zip(point(),[50,0]))
 x.locator('#mode').select_option('none');assert all(abs(a-b)<1e-4 for a,b in zip(point(),[50,25]))
 x.locator('#unit').select_option('mm');x.locator('#w').fill('25.4');x.locator('#h').fill('25.4');assert '96 × 96 px' in x.locator('#stats').inner_text()
 with x.expect_download() as d:x.locator('#save').click()
 xml=ET.parse(d.value.path()).getroot();assert xml.attrib['width']=='25.4mm' and xml.attrib['preserveAspectRatio']=='none'
 x.locator('#vw').fill('');assert x.locator('#save').is_disabled();x.reload()
 x.screenshot(path=str(root/'evidence/desktop.png'),full_page=True);x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth<=innerWidth');x.screenshot(path=str(root/'evidence/mobile.png'),full_page=True);assert not errors,errors;b.close()
print('P58 Chromium: native CTM meet/slice/none, units, SVG XML download, invalid blank, mobile PASS')
