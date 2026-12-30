import os,sys,xml.etree.ElementTree as ET,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);ns='{http://www.w3.org/2000/svg}'
def area(poly):return abs(sum(x*v-y*u for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1])))/2
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());polys=page.locator('#board polygon')
  assert polys.count()==10
  # Exact input coordinate edit and too-close refusal.
  page.locator('#point').select_option('0');page.locator('#x').fill('225');page.locator('#y').fill('55');page.locator('#apply').click();assert '距离不足3' in page.locator('#status').inner_text()
  page.locator('#x').fill('0');page.locator('#y').fill('0');page.locator('#apply').click();assert page.locator('#board [data-site="0"]').get_attribute('cx')=='0'
  page.locator('#undo').click();assert page.locator('#board [data-site="0"]').get_attribute('cx')=='80'
  page.locator('#add').click()
  px=page.locator('#board').evaluate('e=>{let p=new DOMPoint(20,20).matrixTransform(e.getScreenCTM());return {x:p.x,y:p.y}}')
  page.mouse.click(px['x'],px['y']);assert polys.count()==11
  page.locator('#select').click();page.locator('#point').select_option('10')
  # Drag via exact SVG position target then test undo; transform point to client coordinates.
  points=page.locator('#board').evaluate('e=>[[20,20],[36,42]].map(p=>{let q=new DOMPoint(...p).matrixTransform(e.getScreenCTM());return [q.x,q.y]})')
  page.mouse.move(*points[0]);page.mouse.down();page.mouse.move(*points[1],steps=4);page.mouse.up()
  assert abs(float(page.locator('#board [data-site="10"]').get_attribute('cx'))-36)<2
  page.locator('#undo').click();assert abs(float(page.locator('#board [data-site="10"]').get_attribute('cx'))-20)<2
  sites=page.locator('#board circle[data-site]').evaluate_all('els=>els.map(e=>[+e.getAttribute("cx"),+e.getAttribute("cy")])')
  page.locator('#show').uncheck()
  with page.expect_download() as d:page.locator('#export').click()
  root=ET.parse(d.value.path()).getroot();v=root.findall(ns+'polygon')
  assert len(v)==11 and not root.findall(ns+'circle')
  polygons=[[tuple(map(float,x.split(','))) for x in a.get('points').split()] for a in v]
  assert abs(sum(area(x) for x in polygons)-640*420)<.01
  for i,poly in enumerate(polygons):
   for x,y in poly:
    di=(x-sites[i][0])**2+(y-sites[i][1])**2
    assert all(di<=(x-u)**2+(y-v)**2+.005 for u,v in sites)
  page.locator('#delete').click();assert polys.count()==10
  page.locator('#undo').click();assert polys.count()==11
  page.locator('#x').fill('');page.locator('#apply').click();assert '坐标无效' in page.locator('#status').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual add/drag/edit and invalid duplicate, undo/delete, export SVG nearest inequalities and area, hide sites, errors/network/overflow zero')
 b.close()
