from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json,gzip
p=Path(__file__).parent;rows=json.loads(gzip.decompress((p/'evidence/raw.json.gz').read_bytes()))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for r in rows:
   a.locator('#case').select_option(str(r['id']))
   for k in ['boundary','even','nonzero','different','mismatch']:assert int(a.locator(f'#metrics [data-k="{k}"]').inner_text())==r[k]
   # native SVG exact rule API, all strictly non-boundary integer coordinates
   for id,k in [('even',3),('nonzero',4)]:
    assert a.locator('#'+id+' path').evaluate('(el,pts)=>pts.every(p=>p[2]||el.isPointInFill(new DOMPoint(p[0],p[1]))===Boolean(p[3]))',[[v[0],v[1],v[2],v[k]] for v in r['points']])
   assert a.locator('#eg rect').count()==1681
  with a.expect_download() as dl:a.locator('#export').click()
  assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS all 12 raw metrics and every non-boundary native isPointInFill point per rule, CSV')
 b.close()
