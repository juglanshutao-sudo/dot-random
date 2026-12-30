import sys,os,math,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(N,C,T,k,eps):
   for a,v in [('N',N),('C',C),('T',T),('k',k),('eps',eps)]:page.locator('#'+a).fill(str(v))
   assert page.locator('#download').is_disabled();page.locator('#run').click();assert page.locator('#download').is_enabled(),page.locator('#status').inner_text()
  run(8,1,1,2,0);assert '全网格模态稳定' in page.locator('#status').inner_text()
  with page.expect_download() as d:page.locator('#download').click()
  rows=list(csv.DictReader(open(d.value.path())));assert len(rows)==81
  assert max(abs(float(r['u'])-float(r['exact'])) for r in rows)<1e-12
  page.locator('#pos').fill('0');assert 't=0' in page.locator('#at').inner_text()
  run(64,1.2,4,62,.01);assert '失稳' in page.locator('#status').inner_text()
  for k in ['profile','err','disp','stats']:assert 'Infinity' not in page.locator('#'+k).inner_html() and 'NaN' not in page.locator('#'+k).inner_html()
  run(8,1.01,4,1,.01);assert '全网格模态稳定' in page.locator('#status').inner_text()
  run(8,1.1,.02,1,0);assert '全网格模态稳定' in page.locator('#status').inner_text()
  for k in ['N','C','T','k','eps']:
   page.locator('#'+k).fill('');page.locator('#run').click();assert page.locator('#download').is_disabled()
   run(8,.9,.1,1,0)
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'C=1 exact CSV, cursor/unstable finite, finite-grid stable and adjusted timestep; blank invalid, no errors/network/overflow')
 b.close()
