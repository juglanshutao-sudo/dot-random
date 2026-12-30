from pathlib import Path
from playwright.sync_api import sync_playwright
import os,xml.etree.ElementTree as E
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for k in range(1,8):
   a.locator('#order').select_option(str(k));assert int(a.locator('#points').inner_text())==4**k;assert int(a.locator('#edges').inner_text())==4**k-1
  a.locator('#order').select_option('3');a.locator('#count').fill('11');a.locator('#mode').select_option('mono')
  with a.expect_download() as dl:a.locator('#export').click()
  r=E.parse(dl.value.path()).getroot();points=r.find('{http://www.w3.org/2000/svg}polyline').get('points').split();assert len(points)==11
  a.locator('#full').click();a.locator('#play').click();a.wait_for_timeout(250);assert 0<int(a.locator('#edges').inner_text())<63;a.locator('#play').click();v=a.locator('#edges').inner_text();a.wait_for_timeout(200);assert a.locator('#edges').inner_text()==v
  a.locator('#count').fill('1');assert a.locator('#plot circle').count()==1
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS seven levels, partial SVG vertices export, play/pause/seek, first point, offline')
 b.close()
