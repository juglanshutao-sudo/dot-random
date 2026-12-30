import sys,os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for n,f in [(2,'runge'),(32,'runge'),(32,'exp'),(2,'exp')]:
   page.fill('#n',str(n));page.select_option('#func',f)
   assert '待重算' in page.locator('#status').inner_text() and page.locator('#result tr').count()==0 and page.locator('#curves polyline').count()==0
   page.click('#solve');assert page.locator('#result tr').count()==2
   assert page.locator('#curves polyline').count()==3 and page.locator('#curves circle').count()==2*(n+1) and page.locator('#errors polyline').count()==2
   for el in page.locator('#curves polyline').all():assert len(el.get_attribute('points').split())==2001
   values=[float(x) for row in page.locator('#result tr').all_inner_texts() for x in row.split('\t')[1:]]
   assert all(math.isfinite(x) and x>=0 for x in values)
   if n==32 and f=='runge':assert values[0]>100 and values[2]<.01,values
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for invalid in ('','1','33','2.5'):
   page.fill('#n',invalid);page.click('#solve');assert page.locator('#result tr').count()==0 and page.locator('#curves polyline').count()==0
  page.click('#reset');assert page.locator('#result tr').count()==2 and page.locator('#n').input_value()=='20'
  assert not err and not net and page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.close();print(width,'actual extreme degree2/32 and two functions, 2001 points, stale clear, invalid/reset, no error/network/overflow')
 b.close()
