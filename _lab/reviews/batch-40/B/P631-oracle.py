import json,gzip,subprocess,random,numpy as np
from scipy.ndimage import label,convolve
from reference import thin_ref
def metrics(a):
 n=convolve(a.astype(int),np.ones((3,3),int),mode='constant')-a
 return {'count':int(a.sum()),'end':int((a&(n==1)).sum()),'isolated':int((a&(n==0)).sum()),'components':label(a,np.ones((3,3)))[1],'holes':label(~np.pad(a,1))[1]-1}
def verify(r):
 n=r['n'];a=np.array(r['mask'],bool).reshape(n,n);out,h=thin_ref(a,'zhang' if r['method']=='zs' else'gh')
 frames=[a]+h+[out]
 assert len(frames)==len(r['frames'])
 for i,f in enumerate(frames):
  assert np.array_equal(f.ravel(),r['frames'][i]),(n,r['method'],i)
  assert metrics(f)==r['metrics'][i]
if __name__=='__main__':
 rows=json.loads(gzip.open('evidence/raw.json.gz','rb').read());assert len(rows)==36
 for r in rows:verify(r)
 rng=random.Random(631);cases=[]
 for n in [4,7,11,16]:
  for dens in [.15,.5,.9]:
   a=[int(rng.random()<dens) for _ in range(n*n)]
   for m in ['zs','gh']:cases.append([n,a,m])
 js="const T=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([n,a,method])=>({n,mask:a,method,...T.thin(n,a,method)}))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for r in out:verify(r)
 print('PASS 36 archived +24 fresh random masks, vectorized independent synchronous thinning every full cycle, SciPy component/holes/eight-neighbor endpoint metrics')
