import os,xml.etree.ElementTree as ET
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 x=b.new_page(viewport={'width':1180,'height':900},accept_downloads=True);errs=[];x.on('pageerror',lambda e:errs.append(str(e)));x.goto((p/'index.html').as_uri())
 assert x.locator('#canvas circle[data-i]').count()==7
 pt=x.locator('#canvas circle[data-i="1"]').bounding_box();g=x.locator('#canvas').bounding_box();x.mouse.move(pt['x']+pt['width']/2,pt['y']+pt['height']/2);x.mouse.down();x.mouse.move(g['x']+g['width']*.3,g['y']+g['height']*.25,steps=3);x.mouse.up();assert x.evaluate('Math.abs(ps[1][0]-180)<2')
 x.locator('#undo').click();assert x.evaluate('ps[1][0]===95')
 x.locator('#canvas circle[data-i="3"]').click();x.locator('#align').click();assert x.evaluate('join(ps,3).error<1e-8')
 length=x.evaluate('length(ps.slice(0,4))');x.locator('#split').click();assert x.locator('#canvas circle[data-i]').count()==10;assert abs(x.evaluate('length(ps.slice(0,4))+length(ps.slice(3,7))')-length)<.03
 x.locator('#append').click();assert x.locator('#canvas circle[data-i]').count()==13;x.locator('#remove').click();assert x.locator('#canvas circle[data-i]').count()==10
 x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 with x.expect_download() as d:x.locator('#export').click()
 f=p/'evidence/curve.svg';d.value.save_as(f);r=ET.parse(f).getroot();ns={'s':'http://www.w3.org/2000/svg'};assert r.find('s:path',ns).attrib['d'].count(' C ')==3
 x.set_viewport_size({'width':390,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True)
 assert not errs,errs;b.close();print('PASS dragging, undo, C1 handle alignment, exact split length tolerance, append/remove, parsed SVG & phone')
