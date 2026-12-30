from common import *
import numpy as np,gzip,math
from scipy.ndimage import distance_transform_edt
def ref(n,mask,extra):
 m=np.array(mask).reshape(n,n); indices=np.arange(n*n).reshape(n,n); yy,xx=np.indices(m.shape)
 truth=np.zeros((n,n),int);labels=np.zeros_like(truth);ed=np.zeros_like(truth,float);ad=np.zeros_like(ed)
 for t in [0,1]:
  seed=indices[m==t];targets=indices[m!=t];ys,xs=np.divmod(seed,n)
  # exact tie labels by sorted row-major seeds; chunk query avoids heavy matrix.
  flat=truth.ravel()
  for batch in np.array_split(targets,max(1,len(targets)//128)):
   y,x=np.divmod(batch,n);dd=(x[:,None]-xs)**2+(y[:,None]-ys)**2;flat[batch]=seed[np.argmin(dd,axis=1)]
  # independent 2D vectorized translated arrays, combined integer distance/label ordering.
  a=np.where(m==t,indices,-1);steps=[2**k for k in range(math.ceil(math.log2(n))-1,-1,-1)]+([1] if extra else [])
  for s in steps:
   z=np.pad(a,s,constant_values=-1)
   candidates=np.stack([z[s+dy:s+dy+n,s+dx:s+dx+n] for dy in [-s,0,s] for dx in [-s,0,s]])
   y,x=np.divmod(candidates,n);d=(xx-x)**2+(yy-y)**2
   score=np.where(candidates>=0,d*(n*n)+candidates,10**12)
   a=np.take_along_axis(candidates,np.argmin(score,axis=0)[None,:,:],axis=0)[0]
  labels[m!=t]=a[m!=t]
  assert (a[m!=t]>=0).all()
 ed=distance_transform_edt(m==0)-distance_transform_edt(m==1)
 y,x=np.divmod(labels,n);ad=np.sqrt((xx-x)**2+(yy-y)**2)*np.where(m,-1,1)
 return ed.ravel(),ad.ravel(),truth.ravel(),labels.ravel()
def check(r):
 n=r['n'];e,a,t,l=ref(n,r['mask'],r['extra'])
 assert np.array_equal(t,r['truth']) and np.array_equal(l,r['labels'])
 assert np.allclose(e,r['exact'],rtol=0,atol=1e-12) and np.allclose(a,r['approx'],rtol=0,atol=1e-12)
 err=np.abs(e-a);assert abs(err.max()-r['max'])<1e-12 and abs(err.mean()-r['mae'])<1e-12 and (err>1e-12).sum()==r['mismatch'] and (t!=l).sum()==r['labelMismatch']
 return err
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='beb8918f4b017466dac4b59417ed25bb7f32683b47c6abdd160a3fccb909cbf5';b=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(b).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().strip();raw=json.loads(b);assert len(raw)==72
 rng=random.Random(551);cases=[]
 for n in [3,7,11,17,33,48]:
  for ex in [0,1]:
   m=[int(rng.random()<.1) for _ in range(n*n)]; m[0]=0;m[-1]=1
   cases.append(dict(n=n,mask=m,extra=ex))
 out=candidate(p,'const J=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(r=>({...r,...J.compare(r.n,r.mask,r.extra)}))))')
 errs=[check(r) for r in raw+out];print('PASS 72 archived +12 random masks',sum(map(len,errs)),'pixels exact signed + canonical ties, independent JFA passes, max discrepancy',max(x.max() for x in errs))
