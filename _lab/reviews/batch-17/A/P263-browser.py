import sys,os,json,gzip,csv,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);archive=json.loads(gzip.decompress((p/'evidence/raw.json.gz').read_bytes()));rows=list(csv.DictReader(open(p/'evidence/experiment.csv')))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for r in archive:
   page.select_option('#case',str(r['id']));lo=[min(p[i] for p in r['pts']) for i in [0,1]];hi=[max(p[i] for p in r['pts']) for i in [0,1]];span=max(1,hi[0]-lo[0],hi[1]-lo[1]);mid=[(a+b)/2 for a,b in zip(lo,hi)]
   assert int(page.locator('#metrics [data-k="h"]').inner_text())==len(r['truth'])
   for id,box in [('mc','mm'),('jm','jmstat')]:
    for k in ['comp','turn','tie']:assert int(page.locator(f'#{box} [data-k="{k}"]').inner_text())==r[id][k]
    pts=r[id]['hull'];color='#32857b' if id=='mc' else '#ad7242';actual=page.locator(f'#{id} circle[fill="{color}"]').evaluate_all('(els)=>els.map(e=>[+e.getAttribute("cx"),+e.getAttribute("cy")])')
    expect=[[200+(x-mid[0])*350/span,200-(y-mid[1])*350/span] for x,y in pts]
    assert len(actual)==len(expect) and all(abs(a-b)<1e-10 for xy,uv in zip(actual,expect) for a,b in zip(xy,uv))
    bounds=page.locator('#'+id+' circle').evaluate_all('(els)=>els.map(e=>{let b=e.getBBox();return [b.x,b.y,b.x+b.width,b.y+b.height]})');assert all(0<=z[0]<=z[2]<=400 and 0<=z[1]<=z[3]<=400 for z in bounds)
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  with page.expect_download() as d:page.click('#export')
  assert list(csv.DictReader(open(d.value.path())))==rows
  assert not err and not net
  page.close();print(w,'all54 actual cases, both hull SVG geometry & bounded circles, counters/CSV')
 b.close()
