from common import *
import numpy as np,gzip,math
def metrics(a):
 a=np.array(a);h=np.bincount(a,minlength=256);p=h[h>0]/len(a)
 return dict(hist=h.tolist(),mean=float(a.mean()),sd=float(a.std()),entropy=float(-p@np.log2(p)),sat=int(h[0]+h[-1]),range=int(a.max()-a.min()),levels=len(p))
def ref(a,p):
 a=np.array(a,dtype=int);n=len(a);v,iv,counts=np.unique(a,return_inverse=True,return_counts=True);cdf=np.cumsum(counts)
 # CDF from unique observed values and ranks, percentiles via partition order statistics.
 loidx=math.ceil(n*p/100)-1;hiidx=math.ceil(n*(100-p)/100)-1;part=np.partition(a,[loidx,hiidx]);lo,hi=map(int,part[[loidx,hiidx]])
 D=n-counts[0]
 eq=a.copy() if not D else ((2*255*(cdf[iv]-counts[0])+D)//(2*D))
 d=hi-lo;st=a.copy() if not d else (2*255*np.clip(a-lo,0,d)+d)//(2*d)
 return dict(eq=eq.tolist(),st=st.tolist(),lo=lo,hi=hi,clipped=0 if not d else int(((a<lo)|(a>hi)).sum()),metrics=dict(orig=metrics(a),eq=metrics(eq),st=metrics(st)))
def check(a,p,r):
 q=ref(a,p);e=0
 for k in ['eq','st','lo','hi','clipped']:assert q[k]==r[k]
 for m in ['orig','eq','st']:
  for k,v in q['metrics'][m].items():
   if k=='hist':assert v==r['metrics'][m][k]
   else:e=max(e,abs(v-r['metrics'][m][k]));assert e<1e-10
 return e
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='04db4b6f26943ad9e7c1b8f33cb69ba88781f5390932ba221c1654689947d97e';blob=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().strip();raw=json.loads(blob);assert len(raw)==30
 rng=random.Random(647);cases=[]
 for _ in range(45):
  a=[rng.randrange(256) for _ in range(rng.randrange(1,2049))];cases.append([a,rng.choice([2,5,10])])
 cases += [[[11]*100,10],[[0]*99+[255],2],[[0],5],[[0,1,2,3,4],10]]
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([a,p])=>M.compare(a,p))))')
 err=[check(r['raw'],r['p'],r) for r in raw]+[check(a,p,r) for (a,p),r in zip(cases,got)]
 print('PASS 30 archive +49 new,',sum(len(r['raw']) for r in raw)+sum(len(a) for a,p in cases),'pixels each transform, independent unique rank/partition exact mappings; max stat error',max(err))
