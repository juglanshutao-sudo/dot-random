import sys,os,json,gzip,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);archive=json.loads(gzip.decompress((p/'evidence/raw.json.gz').read_bytes()));rows=list(csv.DictReader(open(p/'evidence/experiment.csv')))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for r in archive:
   page.select_option('#case',str(r['id']))
   for k in ['boundary','even','nonzero','different','mismatch']:assert int(page.locator(f'#metrics [data-k="{k}"]').inner_text())==r[k]
   for id,grid,idx,rule in [('even','eg',3,'evenodd'),('nonzero','ng',4,'nonzero')]:
    assert page.locator('#'+id+' path').get_attribute('fill-rule')==rule
    path=' '.join('M'+'L'.join(' '.join(map(str,p)) for p in poly)+'Z' for poly in r['paths']);assert page.locator('#'+id+' path').get_attribute('d')==path
    actual=page.locator('#'+grid+' rect').evaluate_all('(els)=>els.map(e=>[+e.getAttribute("x"),+e.getAttribute("y"),e.getAttribute("fill")])')
    want=[]
    for pt in r['points']:
     x,y,bd,e,n=pt[:5];v=pt[idx];col='#8d639f' if bd else '#c98043' if v and e!=n else '#438d88' if v else '#fbfaf1'
     want.append([x-.45,y-.45,col])
    assert actual==want
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  with page.expect_download() as d:page.click('#export')
  assert list(csv.DictReader(open(d.value.path())))==rows
  assert not err and not net
  page.close();print(w,'all12 actual cases, both fill-rule paths, 40344 grid colors, metrics and CSV')
 b.close()
