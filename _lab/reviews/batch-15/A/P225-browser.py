import sys,os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  page.click('#coarse');assert '出界或发散' in page.locator('#status').inner_text()
  assert page.locator('#result tr').count()==3
  for row in page.locator('#result tr').all_inner_texts():
   a=row.split('\t')
   if '发散' in a[0] or '出界' in a[0]:assert a[-1]=='—'
  for y,r,T,N in [(0,10,30,8192),(1,10,.1,1),(.2,0,30,1),(.2,1,4,256)]:
   for k,v in [('y0',y),('r',r),('T',T),('N',N)]:page.fill('#'+k,str(v))
   assert not page.locator('#result tr').count() and not page.locator('#curve polyline').count()
   page.click('#solve');assert '三法均完整' in page.locator('#status').inner_text()
   rows=[a.split('\t') for a in page.locator('#result tr').all_inner_texts()];assert len(rows)==3
   for i,a in enumerate(rows):
    assert int(a[4])==N*[1,2,4][i]
    if y in (0,1) or r==0:assert float(a[1])==0 and float(a[2])==0 and a[-1]=='—'
   assert page.locator('#curve polyline').count()==4 and page.locator('#error polyline').count()==3
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for id,v in [('y0','.5'),('r','3'),('T','9'),('N','64')]:
   page.click('#reset');page.fill('#'+id,v);assert '待重算' in page.locator('#status').inner_text() and page.locator('#result tr').count()==0 and page.locator('#curve polyline').count()==0
  for bad in ('','0','8193'):
   page.fill('#N',bad);page.click('#solve');assert not page.locator('#result tr').count()
  assert not err and not net
  page.close();print(w,'actual coarse failure, equilibria/zero rate, max8192 & eval count, four stale and invalid')
 b.close()
