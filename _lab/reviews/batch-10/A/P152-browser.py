import sys,os,xml.etree.ElementTree as ET,io,re
from pathlib import Path
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);ns='{http://www.w3.org/2000/svg}'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());rects=page.locator('#mosaic rect');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.locator('#threshold').fill('65025');page.locator('#depth').select_option('6');page.locator('#auto').click();assert rects.count()==1
  page.locator('#split').click();assert rects.count()==4
  page.locator('#merge').click();assert rects.count()==1
  page.locator('#undo').click();assert rects.count()==4
  # Supply own synthetic PNG, 64x64 two-color so decoded source exact.
  a=np.zeros((64,64,3),dtype=np.uint8);a[:,:32]=[28,100,180];a[:,32:]=[250,30,70];buf=io.BytesIO();Image.fromarray(a).save(buf,format='PNG')
  page.locator('#file').set_input_files({'name':'review-fixture-'+('longfilename'*12)+'.png','mimeType':'image/png','buffer':buf.getvalue()})
  page.wait_for_function("document.querySelector('#sourceStatus').textContent.includes('review-fixture')");assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.locator('#threshold').fill('0');page.locator('#depth').select_option('6');page.locator('#auto').click();assert rects.count()==4
  assert '重建MSE 0.0000' in page.locator('#global').inner_text()
  with page.expect_download() as d:page.locator('#export').click()
  root=ET.parse(d.value.path()).getroot();rec=np.zeros_like(a);cover=np.zeros((64,64),int)
  for v in root.findall(ns+'rect'):
   x,y,s=[int(v.get(k)) for k in ('x','y','width')];colors=tuple(map(int,re.findall(r'\d+',v.get('fill'))));rec[y:y+s,x:x+s]=colors;cover[y:y+s,x:x+s]+=1
  assert np.array_equal(a,rec) and np.all(cover==1)
  page.locator('#threshold').fill('');page.locator('#auto').click();assert '保留当前树' in page.locator('#message').inner_text() and rects.count()==4
  page.locator('#kind').select_option('0');assert '原创' in page.locator('#sourceStatus').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual auto/manual split+merge/undo, local synthetic PNG, exact 4 leaf SVG pixels/area/MSE0, invalid threshold retains, no errors/network/overflow')
 b.close()
