import sys,os,csv,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(d,s):
   page.locator('#degree').fill(str(d));page.locator('#span').fill(str(s));assert page.locator('#download').is_disabled();page.locator('#solve').click();assert page.locator('#download').is_enabled()
  run(2,1)
  assert page.locator('#results tr').count()==2 and page.locator('#results').inner_text().count('返回解')==2
  with page.expect_download() as d:page.locator('#download').click()
  rows=list(csv.DictReader(open(d.value.path())));assert len(rows)==8
  for row in rows:
   x=float(row['x']);v=[float(row['A'+str(i)]) for i in range(3)];assert all(abs(v[i]-x**i)<1e-13 for i in range(3))
   assert abs(float(row['b'])-sum((-1)**i/(i+1)*v[i] for i in range(3)))<1e-13
  run(10,.001);assert '低于容差' in page.locator('#results').inner_text() and '—' in page.locator('#coeff').inner_text()
  assert 'NaN' not in page.locator('#errors').inner_html() and 'Infinity' not in page.locator('#errors').inner_html()
  for k in ['degree','span']:
   page.locator('#'+k).fill('');page.locator('#solve').click();assert page.locator('#download').is_disabled()
   run(2,.8)
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual robust vs rejected ill-conditioned fits, independent input CSV, blank clear, no errors/network/overflow')
 b.close()
