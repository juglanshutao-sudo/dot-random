import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P184-independent.py').read_text().split('js="const')[0].replace('p=Path(sys.argv[1]).resolve()',''),ns)
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for k in (1,4,7):
   page.select_option('#order',str(k));page.select_option('#mode','segments');assert int(page.locator('#edges').inner_text())==4**k-1
   page.locator('#count').focus();page.keyboard.press('Home');assert int(page.locator('#edges').inner_text())==0
   page.keyboard.press('ArrowRight');assert int(page.locator('#edges').inner_text())==1
   w=float(page.locator('#width').input_value())
   with page.expect_download() as d:page.click('#export')
   ns['checksvg'](Path(d.value.path()).read_text(),k,2,'segments',w)
   page.click('#full');assert int(page.locator('#edges').inner_text())==4**k-1
   with page.expect_download() as d:page.click('#export')
   ns['checksvg'](Path(d.value.path()).read_text(),k,4**k,'segments',w)
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.select_option('#order','4');page.click('#play');page.wait_for_timeout(500);page.click('#play');before=page.locator('#count').input_value();assert 1<int(before)<256;page.wait_for_timeout(300);assert page.locator('#count').input_value()==before
  assert not err and not net
  page.close();print(width,'actual orders1/4/7, keyboard 1/2/full range, exact downloaded SVG, playback pause, offline no errors/overflow')
 b.close()
