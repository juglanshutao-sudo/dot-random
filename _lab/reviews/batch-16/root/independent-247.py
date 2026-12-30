from pathlib import Path
import gzip,hashlib,json,math,os,sys
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
p=next(root.glob('p247-*'));raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());ledger=json.loads((p/'evidence/raw-ledger.json').read_text());assert hashlib.sha256(raw).hexdigest()==ledger['uncompressedSHA256'] and len(raw)==ledger['uncompressedBytes'];rows=json.loads(raw)
n=boundary=different=0
for r in rows:
 b=e=w=d=0
 edges=[(a,z) for ring in r['paths'] for a,z in zip(ring,ring[1:]+ring[:1])]
 for x,y,bd,eo,nz,wn,hits in r['points']:
  on=any((z[0]-a[0])*(y-a[1])==(z[1]-a[1])*(x-a[0]) and min(a[0],z[0])<=x<=max(a[0],z[0]) and min(a[1],z[1])<=y<=max(a[1],z[1]) for a,z in edges)
  assert bool(bd)==on
  if on:b+=1
  else:
   angle=0
   for a,z in edges:
    ax,ay=a[0]-x,a[1]-y;zx,zy=z[0]-x,z[1]-y
    angle+=math.atan2(ax*zy-ay*zx,ax*zx+ay*zy)
   winding=round(angle/(2*math.pi));assert abs(angle-2*math.pi*winding)<1e-10
   assert winding==wn and (abs(winding)%2)==eo and bool(winding)==bool(nz)
   e+=eo;w+=nz;d+=eo!=nz
  n+=1
 assert (b,e,w,d)==(r['boundary'],r['even'],r['nonzero'],r['different'])
 boundary+=b;different+=d
assert n==20172 and len(rows)==12
print('P247',hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),n,'angular winding exact boundary',boundary,different,'raw SHA',ledger['uncompressedSHA256'])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':800},offline=True);pg=c.new_page();err=[];remote=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((p/'index.html').as_uri())
  for r in rows:
   pg.locator('#case').select_option(str(r['id']))
   for k in ('boundary','different'):assert int(pg.locator(f'#metrics [data-k="{k}"]').inner_text())==r[k]
   # independent selected midpoints and all nonboundary points whose fill rules differ
   pts=[v for v in r['points'] if not v[2] and (v[3]!=v[4] or (v[0]%5==0 and v[1]%5==0))]
   for id,k in [('even',3),('nonzero',4)]:
    assert pg.locator('#'+id+' path').evaluate('(el,pts)=>pts.every(p=>el.isPointInFill(new DOMPoint(p[0],p[1]))===Boolean(p[2]))',[[v[0],v[1],v[k]] for v in pts])
  with pg.expect_download() as dl:pg.locator('#export').click()
  assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert not err and not remote and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  print(width,'all 12 cases native SVG differences, independent raw count and download PASS');c.close()
 b.close()
