import sys,os,xml.etree.ElementTree as ET
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());cells=page.locator('#grid button');poly=page.locator('#preview polygon')
  page.locator('#blank').click();assert poly.count()==0
  page.locator('#paint').click();cells.nth(0).click();assert poly.count()==3
  page.locator('#layer').select_option('1');cells.nth(0).click();assert poly.count()==5
  page.locator('#palette button').nth(2).click();cells.nth(0).click();assert poly.count()==5
  page.locator('#undo').click();assert poly.count()==5
  points0=poly.evaluate_all('x=>x.map(y=>y.getAttribute("points"))')
  page.locator('#rotate').click();assert poly.count()==5
  assert poly.evaluate_all('x=>x.map(y=>y.getAttribute("points"))')!=points0
  for _ in range(3):page.locator('#rotate').click()
  assert poly.evaluate_all('x=>x.map(y=>y.getAttribute("points"))')==points0
  with page.expect_download() as d:page.locator('#export').click()
  tree=ET.parse(d.value.path());pts=[e.get('points') for e in tree.getroot().findall('{http://www.w3.org/2000/svg}polygon')]
  assert pts==points0
  page.locator('#erase').click();cells.nth(0).click();assert poly.count()==3
  page.locator('#undo').click();assert poly.count()==5
  page.locator('#sample').click();assert poly.count()>5
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'layer, paint/erase/undo, 4 rotations, exact XML export, no errors/network/overflow')
 b.close()
