import gzip,json,hashlib,numpy as np
from pathlib import Path
raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw-sha256.txt').read_text().strip()
a=json.loads(raw);maxerr=0
for r in a:
 p=np.array(r['p']);alpha=r['a'];n=r['n'];m=[0,0,0]
 for i,s in enumerate(r['rows']):
  q=p[i:i+4];h=np.linalg.norm(np.diff(q,axis=0),axis=1)**alpha;t=np.r_[0,np.cumsum(h)]
  # independent Hermite tangent form with local normalized parameter
  v1=h[1]*((q[1]-q[0])/h[0]-(q[2]-q[0])/(h[0]+h[1])+(q[2]-q[1])/h[1])
  v2=h[1]*((q[2]-q[1])/h[1]-(q[3]-q[1])/(h[1]+h[2])+(q[3]-q[2])/h[2])
  def herm(u):
   u=np.asarray(u)[:,None];return (2*u**3-3*u**2+1)*q[1]+(u**3-2*u**2+u)*v1+(-2*u**3+3*u**2)*q[2]+(u**3-u**2)*v2
  u=np.linspace(0,1,513);v=herm(u);c=herm(np.linspace(0,1,n+1));err=max(np.max(abs(v-s['dense'])),np.max(abs(c-s['coarse'])));maxerr=max(err,maxerr);assert err<1e-9
  d=q[2]-q[1];pr=(v-q[1])@d/(d@d);dev=np.max(np.linalg.norm(v-q[1]-np.clip(pr,0,1)[:,None]*d,axis=1));over=np.max(np.maximum(np.maximum(0,-pr),pr-1))*np.linalg.norm(d);idx=np.minimum((u*n).astype(int),n-1);w=(u*n-idx)[:,None];sample=np.max(np.linalg.norm(v-(c[idx]*(1-w)+c[idx+1]*w),axis=1));m=np.maximum(m,[dev,over,sample])
 assert np.max(abs(np.array([r['maxDev'],r['maxOver'],r['maxSample']])-m))<1e-8
print('cases',len(a),'max independent coordinate difference',maxerr)
for r in a:
 if r['n']==8:print(r['name'],r['a'],'deviation',r['maxDev'],'overrun',r['maxOver'],'8-sample interpolation error',r['maxSample'])
