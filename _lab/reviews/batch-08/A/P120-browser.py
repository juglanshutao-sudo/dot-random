import sys,os,xml.etree.ElementTree as ET
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());gallery=page.locator('#gallery button')
  for k,n in [('all',35),('invalid',24),('valid',11)]:
   page.locator('#filter').select_option(k);assert gallery.count()==n
   if k=='invalid':
    assert page.locator('#export').is_disabled() and page.locator('#print').is_disabled()
   elif k=='valid':
    for i in range(11):
     gallery.nth(i).click();assert page.locator('#export').is_enabled()
     page.locator('#size').fill('40');page.locator('#update').click()
     with page.expect_download() as d:page.locator('#export').click()
     tree=ET.parse(d.value.path()).getroot();ns='{http://www.w3.org/2000/svg}'
     rects=tree.findall(ns+'rect');lines=tree.findall(ns+'line')
     assert len(rects)==6 and all(z.get('width')=='40' and z.get('height')=='40' for z in rects)
     assert len(lines)==19 and sum('stroke-dasharray' in z.attrib for z in lines)==5
     assert tree.get('width').endswith('mm') and tree.get('height').endswith('mm')
    page.locator('#size').fill('');page.locator('#update').click();assert '仍用 40mm' in page.locator('#message').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'35/24/11 real gallery filters, invalid export disabled, all11 actual SVG40mm cuts/folds, blank retained, no network/error/overflow')
 b.close()
