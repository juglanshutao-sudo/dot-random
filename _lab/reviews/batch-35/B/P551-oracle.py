import numpy as np,json,gzip,hashlib
from pathlib import Path
from scipy.ndimage import distance_transform_edt
def jfa(mask,t,extra):
 n=mask.shape[0];Y,X=np.mgrid[:n,:n];idx=Y*n+X;a=np.where(mask==t,idx,-1)
 steps=[2**i for i in range(int(np.ceil(np.log2(n)))-1,-1,-1)]+([1]if extra else [])
 for step in steps:
  best=a.copy();cost=np.where(a>=0,(X-a%n)**2+(Y-a//n)**2,10**9)
  for dx in [-step,0,step]:
   for dy in [-step,0,step]:
    xx=X+dx;yy=Y+dy;good=(xx>=0)&(xx<n)&(yy>=0)&(yy<n)
    cand=a[np.clip(yy,0,n-1),np.clip(xx,0,n-1)]
    d=(X-cand%n)**2+(Y-cand//n)**2
    select=good&(cand>=0)&((d<cost)|((d==cost)&(cand<best)))
    best[select]=cand[select];cost[select]=d[select]
  a=best
 return a
def check(r):
 n=r['n'];m=np.array(r['mask']).reshape(n,n);Y,X=np.mgrid[:n,:n];z=np.arange(n*n);xx=X.ravel();yy=Y.ravel()
 ref=distance_transform_edt(m==0)-distance_transform_edt(m==1)
 assert np.allclose(ref.ravel(),r['exact'],atol=1e-12,rtol=0)
 labels=np.where(m==0,jfa(m,1,r['extra']),jfa(m,0,r['extra'])).ravel();assert np.array_equal(labels,r['labels'])
 truth=np.array(r['truth'])
 for t in [0,1]:
  seed=z[m.ravel()==t];target=z[m.ravel()!=t]
  # group target rows for memory bounded independent Euclidean tie check.
  for k in range(0,len(target),256):
   q=target[k:k+256];d=(xx[q,None]-xx[seed])**2+(yy[q,None]-yy[seed])**2
   assert np.array_equal(seed[np.argmin(d,axis=1)],truth[q])
 approx=np.where(m.ravel()==0,1,-1)*np.sqrt((xx-xx[labels])**2+(yy-yy[labels])**2)
 assert np.allclose(approx,r['approx'],atol=1e-12,rtol=0)
 e=abs(approx-ref.ravel())
 assert (e>1e-12).sum()==r['mismatch'] and abs(e.max()-r['max'])<1e-12 and abs(e.mean()-r['mae'])<1e-12
 assert (truth!=labels).sum()==r['labelMismatch']
if __name__=='__main__':
 raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw-sha256.txt').read_text().strip()
 r=json.loads(raw)
 for a in r:check(a)
 print('PASS',len(r),'archives',sum(a['n']**2 for a in r),'cells, independent Euclidean EDT, stable tie and vectorized synchronous jump-step replay')
