import os
from pathlib import Path
from xml.etree import ElementTree as ET
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);x=b.new_page(viewport={'width':1440,'height':900});err=[];req=[];x.on('pageerror',lambda e:err.append(str(e)));x.on('request',lambda e:req.append(e.url));x.goto((p/'index.html').as_uri());x.screenshot(path=str(p/'evidence/desktop.png'),full_page=True)
 for i in range(3):
  x.locator(f'[data-preset="{i}"]').click();count=x.evaluate('result.segments.length');assert count>0 and x.locator('#preview path').count()==count
 x.locator('#axiom').fill('F');assert x.locator('#export').is_disabled();x.locator('#rules').fill('F=F[+F]F');x.locator('#iter').fill('2');x.locator('#angle').fill('90');x.locator('#run').click();assert x.evaluate('result.segments.length===9')
 with x.expect_download() as dl:x.locator('#export').click()
 dl.value.save_as(p/'evidence/example.svg');r=ET.parse(p/'evidence/example.svg').getroot();assert len(r.findall('{http://www.w3.org/2000/svg}path'))==9
 x.locator('#rules').fill('F=F[');x.locator('#run').click();assert '括号' in x.locator('#status').inner_text() and x.locator('#export').is_disabled()
 x.locator('#rules').fill('F=FFFFFFFFFF');x.locator('#iter').fill('8');x.locator('#run').click();assert '40000' in x.locator('#status').inner_text()
 x.locator('[data-preset="2"]').click();x.locator('#iter').fill('');x.locator('#run').click();assert '迭代' in x.locator('#status').inner_text()
 x.locator('[data-preset="1"]').click();x.set_viewport_size({'width':320,'height':844});assert x.evaluate('document.documentElement.scrollWidth===innerWidth');x.screenshot(path=str(p/'evidence/mobile.png'),full_page=True);assert not err and all(z.startswith(('file:','data:','blob:')) for z in req);b.close()
 print('PASS three original presets, custom rules/9 paths SVG, invalid bracket, expansion cap, stale/blank inputs, 1440/320 offline')
