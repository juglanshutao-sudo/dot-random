from pathlib import Path
from fractions import Fraction as F
import gzip,hashlib,json,math,os,sys,collections
import numpy as np
from scipy.spatial import ConvexHull
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
def find(pid):return next(root.glob('p'+pid+'-*'))
def digest(p):return hashlib.sha256((p/'index.html').read_bytes()).hexdigest()
p=find('263');raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());land=json.loads((p/'evidence/raw-ledger.json').read_text());assert hashlib.sha256(raw).hexdigest()==land['uncompressedSHA256'];rows=json.loads(raw)
wins=collections.Counter();n=0
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
for r in rows:
 pts=sorted(set(map(tuple,r['pts'])));assert len(pts)==r['unique'];n+=len(r['pts'])
 if len(pts)<3 or all(cross(pts[0],pts[-1],a)==0 for a in pts):
  truth=set(pts[:1]+pts[-1:])
 else:
  a=np.array(pts);truth={pts[i] for i in ConvexHull(a).vertices}
 assert truth==set(map(tuple,r['truth']))
 for k in ('mc','jm'):
  hull=[tuple(x) for x in r[k]['hull']];assert set(hull)==truth and len(hull)==len(truth)
  if len(hull)>2:
   assert all(cross(hull[i-1],hull[i],hull[(i+1)%len(hull)])>0 for i in range(len(hull)))
   assert all(cross(a,b,v)>=0 for a,b in zip(hull,hull[1:]+hull[:1]) for v in pts)
 a,b=r['mc']['turn'],r['jm']['turn'];wins['MC' if a<b else 'JM' if b<a else 'tie']+=1
assert len(rows)==54
print('P263',digest(p),len(rows),n,'input points, independent Qhull+integer convex containment',dict(wins),'raw SHA',land['uncompressedSHA256'])
q=find('267');rows2=json.loads((q/'evidence/experiment.json').read_text());count=collections.Counter();zero=collections.Counter()
def decode(o):return F(int(o['n']),int(o['d']))
def pair(v):
 if len(v)<2:return v[0] if v else 0.
 m=len(v)//2;return pair(v[:m])+pair(v[m:])
for r in rows2:
 a=r['xs'];xs=list(map(float,a));dec=sum(map(F,a),F(0));binary=sum(map(F.from_float,xs),F(0));assert decode(r['decimal'])==dec and decode(r['binary'])==binary
 s=0.
 for v in xs:s+=v
 k=0.;c=0.
 for v in xs:
  y=v-c;t=k+y;c=(t-k)-y;k=t
 errs={}
 for m,v,ops in [('naive',s,len(xs)),('kahan',k,4*len(xs)),('pairwise',pair(xs),len(xs)-1)]:
  assert v==float(r[m]['value']) and r[m]['ops']==ops
  e=F.from_float(v)-binary;assert e==decode(r[m]['error']);errs[m]=abs(e);zero[m]+=e==0
 best={m for m,e in errs.items() if e==min(errs.values())};assert best==set(r['best']);count.update(best)
assert len(rows2)==180
print('P267',digest(q),len(rows2),'Fraction exact decimal/binary and actual add-sub replay',dict(count),dict(zero))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  for z in (p,q):
   c=b.new_context(viewport={'width':width,'height':800},offline=True);pg=c.new_page();err=[];remote=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((z/'index.html').as_uri())
   if z==p:
    for i in (0,27,45,53):
     r=rows[i];pg.locator('#case').select_option(str(i+1));assert int(pg.locator('#metrics [data-k=h]').inner_text())==len(r['truth'])
    with pg.expect_download() as dl:pg.locator('#export').click()
    assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
   else:
    pg.locator('#cancel').click();assert 'kahan：0 · 误差 -1' in pg.locator('#rows').inner_text()
    pg.locator('#source').fill('9'*30+'e100 1e-100');pg.locator('#run').click();assert pg.locator('#dec').evaluate('e=>e.scrollWidth<=e.clientWidth+1') and pg.locator('#bin').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
    with pg.expect_download() as dl:pg.locator('#export').click()
    assert json.loads(Path(dl.value.path()).read_text())==rows2
   assert not err and not remote and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(z.name,width)
   print(z.name,width,'actual offline PASS');c.close()
 b.close()
