import sys,os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P285-independent.py').read_text().split('raw=gzip.decompress')[0].replace('p=Path(sys.argv[1])',''),ns)
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for n,offset,scale,order,seed in [(1,5.27864054311067e-10,1e-9,'raw',0),(4096,-1e12,1e6,'desc',4294967295),(4096,1e12,1e-9,'asc',0),(128,0,1e-9,'raw',0)]:
   for id,v in [('n',n),('offset',offset),('scale',scale),('seed',seed)]:page.fill('#'+id,str(v))
   page.select_option('#order',order);assert not page.locator('#result').inner_text();page.click('#run');assert page.locator('#result').inner_text() and not page.locator('#err').inner_text()
   a=ns['generate'](n,offset,scale,order,seed);r=ns['ref'](a);assert page.locator('#fraction').inner_text()==f"精确有理参照 {r['fraction']['num']} / {r['fraction']['den']}"
   rows=[x.split('\t') for x in page.locator('#table tr').all_inner_texts()[1:]];assert len(rows)==2
   for k,row in zip(['naive','welford'],rows):
    assert math.isclose(float(row[1]),r[k],rel_tol=2e-9,abs_tol=1e-300)
    assert math.isclose(float(row[2]),abs(r[k]-r['exact']),rel_tol=2e-9,abs_tol=1e-300)
    if not r['exact']:assert row[3]=='不定义'
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for id,v in [('n','256'),('offset','1000000'),('scale','1'),('seed','1'),('order','desc')]:
   page.click('#run');assert page.locator('#result').inner_text()
   if id=='order':page.select_option('#order',v)
   else:page.fill('#'+id,v)
   assert not page.locator('#result').inner_text() and not page.locator('#fraction').inner_text()
  for bad in ('','0','4097'):
   page.fill('#n',bad);page.click('#run');assert not page.locator('#result').inner_text() and page.locator('#err').inner_text()
  assert not err and not net
  page.close();print(w,'actual repaired tiny cancellation singleton, max4096 & zero variance, exact fraction/actual variance, all5 stale & invalid')
 b.close()
