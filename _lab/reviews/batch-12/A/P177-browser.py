import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  page.locator('#cap').fill('1');page.locator('#initial').select_option('checker');page.locator('#solve').click()
  assert page.locator('#status').inner_text()=='至少一种达到上限仍未收敛' and page.locator('#result tr').count()==2
  assert all(row.split('\t')[1]=='1' for row in page.locator('#result tr').all_inner_texts()),page.locator('#result').inner_text()
  page.locator('#cap').fill('');page.locator('#solve').click();assert page.locator('#result tr').count()==0 and page.locator('#j rect').count()==0
  page.locator('#reset').click();assert '两法均' in page.locator('#status').inner_text();assert page.locator('#j rect').count()==289 and page.locator('#g rect').count()==289
  assert page.locator('#trace polyline').count()==2 and '未收敛' not in page.locator('#result').inner_text()
  for k,v in [('N','8'),('initial','checker'),('tol','0.0001'),('cap','4')]:
   assert page.locator('#result tr').count()==2
   if k=='cap':page.fill('#'+k,v)
   else:page.select_option('#'+k,v)
   assert '待重算' in page.locator('#status').inner_text()
   assert page.locator('#result tr').count()==0 and page.locator('#j rect').count()==0 and page.locator('#g rect').count()==0 and page.locator('#trace polyline').count()==0
   page.click('#solve');assert page.locator('#result tr').count()==2 and page.locator('#trace polyline').count()==2
   page.click('#reset')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth') and not err and not net,(err,net)
  page.close();print(width,'all four param change stale clear/recompute, actual cap-limited one sweep, clear blank, reset converged, all cells and traces, no error/network/overflow')
 b.close()
