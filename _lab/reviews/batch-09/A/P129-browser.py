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
  def run(N,C,T,shape):
   for k,v in [('N',N),('C',C),('T',T)]:page.locator('#'+k).fill(str(v))
   page.locator('#shape').select_option(shape);assert page.locator('#download').is_disabled();page.locator('#run').click();assert page.locator('#download').is_enabled()
  run(16,1,1,'square');assert '满足稳定' in page.locator('#status').inner_text()
  with page.expect_download() as d:page.locator('#download').click()
  rows=list(csv.DictReader(open(d.value.path())));assert len(rows)==272
  assert all(abs(float(r['upwind'])-float(r['reference']))<1e-12 and abs(float(r['LW'])-float(r['reference']))<1e-12 for r in rows)
  page.locator('#pos').fill('0');assert 't=0' in page.locator('#at').inner_text()
  run(128,1.1,2,'square');assert '失稳' in page.locator('#status').inner_text()
  for k in ['profile','error','metrics']:assert 'Infinity' not in page.locator('#'+k).inner_html() and 'NaN' not in page.locator('#'+k).inner_html()
  run(19,.93,.37,'gauss');assert '满足稳定' in page.locator('#status').inner_text()
  for k in ['N','C','T']:
   page.locator('#'+k).fill('');page.locator('#run').click();assert page.locator('#download').is_disabled()
   run(16,.5,.1,'square')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'CFL1 exact CSV all cells/frames, unstable finite, adjusted step, blanks clear, no errors/network/overflow')
 b.close()
