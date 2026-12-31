from common import *
import numpy as np,gzip
from scipy.ndimage import correlate,label,convolve
# precompute 8-bit neighborhood deletion LUT independently using run counts/pair occupancy and mask patterns.
dirs=[(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1)]
kernel=np.zeros((3,3),int)
for k,(x,y) in enumerate(dirs):kernel[y+1,x+1]=1<<k
def table(method,phase):
 lut=np.zeros(256,bool)
 for bits in range(256):
  S={i for i in range(8) if bits>>i&1}
  if method=='zs':
   runs=sum(i in S and (i-1)%8 not in S for i in range(8));triples=[{0,2,4},{2,4,6}] if phase==0 else [{0,2,6},{0,4,6}]
   lut[bits]=2<=len(S)<=6 and runs==1 and not any(q<=S for q in triples)
  else:
   C=sum(a not in S and bool({(a+1)%8,(a+2)%8}&S) for a in (0,2,4,6))
   n1=sum(bool({i,(i+1)%8}&S) for i in (7,1,3,5));n2=sum(bool({i,i+1}&S) for i in (0,2,4,6))
   guard=(6 in S and (bool({4,5}&S) or 7 not in S)) if phase==0 else (2 in S and (bool({0,1}&S) or 3 not in S))
   lut[bits]=C==1 and 2<=min(n1,n2)<=3 and not guard
 return lut
L={(m,k):table(m,k) for m in ['zs','gh'] for k in (0,1)}
def metrics(a):
 v=correlate(a.astype(int),np.ones((3,3),int)-np.eye(3,dtype=int)*0,mode='constant')-a
 return dict(count=int(a.sum()),end=int((a&(v==1)).sum()),isolated=int((a&(v==0)).sum()),components=label(a,np.ones((3,3),int))[1],holes=label(~np.pad(a,1))[1]-1)
def ref(n,m,mask):
 a=np.array(mask,dtype=bool).reshape(n,n);frames=[a.copy()];subs=[]
 for _ in range(n*n+1):
  prev=a.copy()
  for k in range(2):
   code=correlate(a.astype(int),kernel,mode='constant');a=a&~L[m,k][code];subs.append(a.copy())
  frames.append(a.copy())
  if np.array_equal(a,prev):break
 return dict(frames=[q.astype(int).ravel().tolist() for q in frames],subs=[q.astype(int).ravel().tolist() for q in subs],metrics=[metrics(q) for q in frames])
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='aba6cfbbbdccd6a77de58c0cc8227623136fb812a228925acdcd8c7159ea51bf';blob=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().strip();raw=json.loads(blob);assert len(raw)==36
 for r in raw:assert ref(r['n'],r['method'],r['mask'])=={k:r[k] for k in ['frames','subs','metrics']}
 rng=random.Random(631);cases=[]
 for _ in range(24):
  n=rng.choice([5,9,16]);a=[int(rng.random()<rng.choice([.3,.6,.8])) for _ in range(n*n)]
  for m in ['zs','gh']:cases.append([n,a,m])
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([n,a,m])=>M.thin(n,a,m))))')
 for (n,a,m),r in zip(cases,got):assert ref(n,m,a)==r
 print('PASS 36 archived +48 generated arbitrary masks, independent 256-neighborhood LUT and SciPy correlation,',sum(len(r['subs']) for r in raw+got),'subiterations exact and metrics')
