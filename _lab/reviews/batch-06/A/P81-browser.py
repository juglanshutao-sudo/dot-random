import os,sys,csv,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(N,r,T,eps):
   for k,v in [('N',N),('r',r),('T',T),('eps',eps)]:page.locator('#'+k).fill(str(v))
   assert page.locator('#download').is_disabled();page.locator('#run').click();assert page.locator('#download').is_enabled()
  run(64,.8,.1,.01)
  assert '放大模态' in page.locator('#status').inner_text()
  assert 'Infinity' not in page.locator('#stats').inner_text() and 'Infinity' not in page.locator('#at').inner_text()
  for k in ['profile','heat','err']:assert 'NaN' not in page.locator('#'+k).inner_html() and 'Infinity' not in page.locator('#'+k).inner_html()
  with page.expect_download() as d:page.locator('#download').click()
  rows=list(csv.DictReader(open(d.value.path())));assert len(rows)==513*65
  final=[float(x['numeric']) for x in rows[-65:]];assert max(map(abs,final))>1e170 and all(math.isfinite(x) for x in final) and float(rows[-1]['t'])==.1
  page.locator('#pos').fill('0');assert 't=0' in page.locator('#at').inner_text()
  run(8,.51,.1,.01);assert '所有网格模态稳定' in page.locator('#status').inner_text()
  run(8,.52,.1,0);assert '放大模态' in page.locator('#status').inner_text()
  for k in ['N','r','T','eps']:
   page.locator('#'+k).fill('');page.locator('#run').click();assert page.locator('#download').is_disabled() and page.locator('#pos').is_disabled()
   run(8,.5,.025,0)
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'extreme finite RMS/SVG/CSV, r=.51 finite-grid stable vs .52 unstable, blank rejection, no network/errors/overflow')
 b.close()
