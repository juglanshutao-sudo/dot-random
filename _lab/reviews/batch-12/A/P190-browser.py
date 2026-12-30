import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
# import source-independent routine without script top-level by using direct Bellman-Ford below.
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for n,w,start,seed in [(1,0,0,0),(64,0,63,4294967295),(64,64,63,0),(16,2,7,32)]:
   for x,v in [('n',n),('w',w),('start',start),('seed',seed)]:page.fill('#'+x,str(v))
   page.select_option('#type','dense');assert not page.locator('#check').inner_text();page.click('#run');assert '全部距离一致：是' in page.locator('#check').inner_text()
   e=[list(map(int,r.split('\t'))) for r in page.locator('#edges tr').all_inner_texts()[1:]]
   d=[None]*n;d[start]=0
   for _ in range(n-1):
    old=d.copy()
    for a,c,z in e:
     if old[a] is not None and (d[c] is None or d[c]>old[a]+z):d[c]=old[a]+z
    if d==old:break
   records=[x.split('\t') for x in page.locator('#dist tr').all_inner_texts()[1:]]
   assert len(records)==n and all(row[1]==row[2]==('∞' if d[i] is None else str(d[i])) for i,row in enumerate(records))
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for bad in ('','64'):
   page.fill('#start',bad);page.click('#run');assert not page.locator('#check').inner_text() and page.locator('#err').inner_text()
  assert not err and not net
  page.close();print(width,'max64 dense weight64/zero, singleton, full actual distance table Bellman-Ford, clear invalid, offline no errors')
 b.close()
