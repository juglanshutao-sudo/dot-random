import sys,os,csv,math,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(N,seed,sigma,freq):
   for k,v in locals().copy().items():
    if k in ('N','seed','sigma','freq'):page.locator('#'+k).fill(str(v))
   assert page.locator('#download').is_disabled()
   page.locator('#solve').click()
   assert page.locator('#download').is_enabled()
  run(100,0,0,1)
  rows=page.locator('#results tr').all_inner_texts();assert any('相角' in row and '—' in row for row in rows),rows
  assert '0' in page.locator('#results tr').nth(5).inner_text()
  run(5,0,0,2)
  assert '40 ms' in page.locator('#stats').inner_text(),'SMA t90'
  with page.expect_download() as d:page.locator('#download').click()
  rows=list(csv.DictReader(open(d.value.path())))
  assert len(rows)==1200
  for i in range(1200):
   r=rows[i];a=max(0,min(1,(i-200+1)/5));e=0 if i<200 else 1-(2/3)**(i-199)
   assert int(r['i'])==i
   assert abs(float(r['SMA'])-a)<1e-10 and abs(float(r['EMA'])-e)<1e-10
   assert float(r['noise'])==0
  for field in ('seed','N','sigma','freq'):
   page.locator('#'+field).fill('');page.locator('#solve').click()
   assert page.locator('#download').is_disabled()
   assert not page.locator('#results').inner_text()
   run(5,0,0,2)
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'notch no phase, zero seed/noise, SMA/EMA CSV 1200 rows exact, blanks invalid, no errors/network/overflow')
 b.close()
