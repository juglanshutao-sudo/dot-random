from pathlib import Path
import json,gzip,hashlib,os,math
import numpy as np
from scipy.ndimage import median_filter,uniform_filter
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[4]
p=next(root.glob('p343-*'));q=next(root.glob('p349-*'))
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest() in (p/'evidence/raw.sha256').read_text();rows=json.loads(raw);assert len(rows)==48
wins=[0,0,0];max_diff=0
for r in rows:
 c=np.array(r['clean']).reshape(16,16);n=np.array(r['noisy']).reshape(16,16)
 assert np.flatnonzero(c.ravel()!=n.ravel()).tolist()==r['mask']
 med=median_filter(n,size=3,mode='nearest');avg=uniform_filter(n.astype(float),size=3,mode='nearest')
 assert np.array_equal(med.ravel(),r['median']) and np.max(abs(avg.ravel()-r['mean']))<1e-12
 for key,x in [('noisy',n),('median',med),('mean',avg)]:
  mse=np.mean((c-x)**2);edge=[]
  for axis in (0,1):
   d=np.diff(c,axis=axis);e=np.diff(x,axis=axis)-d;edge.extend((e[np.abs(d)>=40]**2).tolist())
  t=r['metrics'][key];assert len(edge)==t['edgePairs'];assert abs(mse-t['mse'])<1e-9;max_diff=max(max_diff,abs(mse-t['mse']))
  assert (t['edgeMSE'] is None) if not edge else abs(np.mean(edge)-t['edgeMSE'])<1e-9
 d=r['metrics']['median']['mse']-r['metrics']['mean']['mse'];wins[0 if d<-1e-10 else 1 if d>1e-10 else 2]+=1
print('P343 all 48 images: scipy nearest-border median & uniform, signed edge gradients and MSE; wins/loss/tie',wins,'max MSE delta',max_diff)
raw=gzip.decompress((q/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest() in (q/'evidence/experiment.sha256').read_text();data=json.loads(raw);assert len(data)==150
cmp=[0,0,0];reachable=0;total=0
for r in data:
 n=r['n'];g=r['g'];N=n*n;total+=N;I=[];J=[]
 for i in range(N):
  if g[i]:continue
  for j in (i-1 if i%n else -1,i+1 if i%n<n-1 else -1,i-n,i+n):
   if 0<=j<N and not g[j]:I.append(i);J.append(j)
 mat=csr_matrix((np.ones(len(I)),(I,J)),shape=(N,N))
 dist=shortest_path(mat,directed=True,indices=0,unweighted=True)[N-1]
 truth=None if np.isinf(dist) else int(dist);reachable+=truth is not None
 for method in ['single','bi']:
  x=r[method];assert x['distance']==truth
  route=x['path']
  if truth is None:assert not route
  else:
   assert route[0]==0 and route[-1]==N-1 and len(route)==truth+1 and len(set(route))==len(route)
   assert all(not g[i] and 0<=i<N for i in route)
   assert all(abs(a//n-b//n)+abs(a%n-b%n)==1 for a,b in zip(route,route[1:]))
 assert sum(x['expanded'] for x in r['bi']['layers'])==r['bi']['expanded']
 assert r['single']['expanded']<=N and r['bi']['expanded']<=2*N
 d=r['single']['expanded']-r['bi']['expanded'];cmp[0 if d>0 else 1 if d<0 else 2]+=1
print('P349 all 150 graphs',total,'cells, reachable',reachable,'independent scipy sparse graph distance/path; bi fewer/more/tie expansions',cmp)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [320,1440]:
  for z in [p,q]:
   pg=b.new_page(viewport={'width':width,'height':850},offline=True,accept_downloads=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) else None);pg.goto((z/'index.html').as_uri())
   if z==p:
    for i in [0,13,31,47]:
     pg.locator('#sample').select_option(str(i));pixels=pg.locator('#mean').evaluate("(c)=>Array.from(c.getContext('2d').getImageData(0,0,16,16).data)")
     assert pixels==[v for x in rows[i]['mean'] for v in [math.floor(x+.5)]*3+[255]]
    with pg.expect_download() as dl:pg.locator('#download').click()
    assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
   else:
    for k,v in [('w','70'),('h','1'),('p','0'),('seed','0')]:pg.locator('#'+k).fill(v)
    assert not pg.locator('#result').inner_text();pg.locator('#run').click();assert '单向 69；双向 69' in pg.locator('#result').inner_text()
    pg.locator('#p').fill('1');pg.locator('#run').click();assert '单向 不可达；双向 不可达' in pg.locator('#result').inner_text()
    pg.locator('#seed').fill('');pg.locator('#run').click();assert not pg.locator('#result').inner_text() and '不可空' in pg.locator('#err').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not errors and not req;pg.close();print(z.name,width,'offline UI PASS')
 b.close()
for z in [p,q]:print(z.name,'SHA256',hashlib.sha256((z/'index.html').read_bytes()).hexdigest())
