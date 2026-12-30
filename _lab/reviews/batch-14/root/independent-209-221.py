from pathlib import Path
import gzip, hashlib, json, math, os, sys, statistics, collections
import numpy as np
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
def find(pid):return next(root.glob('p'+pid+'-*'))
def raw(p):
 j=p/'evidence/experiment.json'
 return json.loads(j.read_bytes() if j.exists() else gzip.decompress((j.parent/(j.name+'.gz')).read_bytes()))
def digest(p):return hashlib.sha256((p/'index.html').read_bytes()).hexdigest()
p=find('209');runs=raw(p);sizes=collections.Counter();count=0
for r in runs:
 A=np.array(r['A']);Q=np.array(r['Q']);l=np.array(r['lambda']);assert np.allclose(A,A.T) and np.allclose(Q.T@Q,np.eye(3)) and np.allclose(np.linalg.eigvalsh(A),sorted(l))
 last=None
 for t in r['trace']:
  x=np.array(t['x']);y=A@x;rho=x@y;resid=np.linalg.norm(y-rho*x);assert abs(np.linalg.norm(x)-1)<1e-13 and abs(rho-t['rho'])<1e-13 and abs(resid-t['residual'])<1e-13
  if last is not None:
   z,prev=last
   if r['method']=='power':
    target=A@z;target/=np.linalg.norm(target);assert abs(x@target)>1-1e-13
   else:
    # Inverse iteration solution normalized: (A-rho I)x is parallel to preceding vector.
    w=(A-prev*np.eye(3))@x;assert np.linalg.norm(w-(w@z)*z)<1e-12
  last=x,rho;count+=1
 assert (r['trace'][-1]['residual']<=r['tol'])==(r['status']=='converged')
 sizes[r['status']]+=1
assert len(runs)==64
print('P209',digest(p),count,'spectral states checked',dict(sizes))
q=find('221');rows=raw(q);seen=set();errors=collections.defaultdict(list);hist=collections.defaultdict(collections.Counter)
for r in rows:
 n,k,t,s=r['n'],r['k'],r['type'],r['seed'];key=(n,k,t,s);assert key not in seen;seen.add(key)
 d=n//k
 expected=list(range(n)) if t=='ramp' else [100*(i%d==0) if t=='periodic' else 100*(i>=n/2) for i in range(n)]
 assert expected==r['data'];mean=statistics.mean(expected);assert abs(mean-r['target'])<1e-12
 for i,m in enumerate(r['methods']):
  ids=m['ids'];assert len(ids)==len(set(ids))==k and all(0<=x<n for x in ids)
  if i==1: assert ids==list(range(k))
  if i==2: assert ids==list(range(0,n,d))
  if i==3: assert ids==list(range(r['offset'],n,d))
  e=statistics.mean(expected[x] for x in ids)-mean;assert abs(e-m['error'])<1e-12
  errors[n,k,t,i].append(e)
  if i==0:hist[n,k,t].update(ids)
assert len(seen)==1200
print('P221',digest(q),len(rows),'raw sample sets checked; independent analytic means/RMSE')
for t in ('ramp','periodic','step'):
 for i in range(4):
  v=errors[120,12,t,i];print(t,i,'bias',round(statistics.mean(v),6),'RMSE',round(math.sqrt(statistics.mean(x*x for x in v)),6))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  for project in (p,q):
   c=b.new_context(viewport={'width':width,'height':800},offline=True);pg=c.new_page();err=[];remote=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None)
   pg.goto((project/'index.html').as_uri())
   if project==p:
    pg.locator('#c1').fill('0');pg.locator('#c2').fill('1');pg.locator('#c3').fill('0');assert pg.locator('#result tr').count()==0
    pg.locator('#solve').click();assert pg.locator('#result tr').count()==2
    print('P209',width,pg.locator('#result').inner_text().replace('\n',' | '))
   else:
    pg.locator('#type').select_option('periodic');pg.locator('#run').click();assert '100.000' in pg.locator('#table').inner_text()
    pg.locator('#seed').fill('4294967296');pg.locator('#run').click();assert pg.locator('#err').inner_text()
    print('P221',width,'periodicity + out-of-range seed validation PASS')
   assert not err and not remote and pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   c.close()
 b.close()
