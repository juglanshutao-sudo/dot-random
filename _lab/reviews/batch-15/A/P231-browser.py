import sys,os,json,csv,gzip,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);archive=[]
for l in json.loads((p/'evidence/raw-ledger.json').read_text()):archive+=json.loads(gzip.decompress((p/'evidence'/l['file']).read_bytes()))
rows=list(csv.DictReader(open(p/'evidence/experiment.csv')))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for r in archive:
   page.select_option('#case',str(r['id']))
   for k,tag,box in [('adaptive','Adaptive','am'),('fixed','Fixed','fm')]:
    pt=page.locator('#'+k+' polyline').last.get_attribute('points').split();assert len(pt)==len(r[k])
    assert all(max(abs(float(x)-(10+q['p'][0])),abs(float(y)-(110-q['p'][1])))<1e-10 for (x,y),q in zip([a.split(',') for a in pt],r[k]))
    for name,v in [('segments',len(pt)-1),('max',r['max'+tag]),('rms',r['rms'+tag])]:
     assert math.isclose(float(page.locator(f'#{box} [data-k="{name}"]').inner_text()),v,rel_tol=5e-6,abs_tol=1e-12)
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  with page.expect_download() as d:page.click('#export')
  assert list(csv.DictReader(open(d.value.path())))==rows
  assert not err and not net
  page.close();print(w,'all30 cases selected, both actual SVG chord paths and numeric metrics checked, complete CSV')
 b.close()
