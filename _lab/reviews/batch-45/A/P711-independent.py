import sys,hashlib,json,gzip,math,subprocess
from pathlib import Path
import numpy as np
from scipy.ndimage import correlate,uniform_filter
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
D=json.loads(raw); assert len(D)==24; mx=0
new=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify([['square',15,.03,.51],['edge',30,.12,.39],['square',45,0,.8],['edge',0,0,.2],['square',30,.12,.22],['square',0,.03,.01]].map(v=>m.experiment(...v))))",str((p/'core.js').resolve())]));D+=new
for a in D:
 im=np.array(a['image']).reshape(32,32)
 gx=correlate(im,np.array([[0,0,0],[-.5,0,.5],[0,0,0]]));gy=correlate(im,np.array([[0,-.5,0],[0,0,0],[0,.5,0]]))
 A=uniform_filter(gx*gx,5)[3:29,3:29];B=uniform_filter(gy*gy,5)[3:29,3:29];C=uniform_filter(gx*gy,5)[3:29,3:29]
 T=np.stack([A,C,C,B],axis=-1).reshape(26,26,2,2)
 vals=np.linalg.eigvalsh(T);R=vals[:,:,0]*vals[:,:,1]-.04*(vals.sum(axis=-1))**2;S=np.maximum(0,vals[:,:,0])
 for name,z in [('h',R),('shi',S)]:
  ref=np.array(a[name]).reshape(32,32)
  assert np.allclose(z,ref[3:29,3:29],atol=1e-12,rtol=0)
  mx=max(mx,np.max(np.abs(z-ref[3:29,3:29])))
  picks=a['hp' if name=='h' else 'sp']; m=a['hm' if name=='h' else 'sm']
  maximum=max(0,z.max());covered=np.zeros((26,26),dtype=bool)
  for d in picks:
   y,x=d['y'],d['x'];assert 3<=x<29 and 3<=y<29 and not covered[y-3,x-3]
   assert abs(z[y-3,x-3]-d['r'])<1e-12 and d['r']>=a['q']*maximum-1e-12
   i,j=np.ogrid[3:29,3:29]; covered|=((i-y)**2+(j-x)**2<=9)
  if maximum>1e-12:assert np.all(covered | (z<a['q']*maximum+1e-12))
  truth=list(map(tuple,a['truth']));tp=0;dist=0
  for d in picks:
   opts=[(math.dist((d['x'],d['y']),q),i) for i,q in enumerate(truth)]
   if opts:
    dd,j=min(opts,key=lambda x:(x[0],-x[1]))
    if dd<=3.5:tp+=1;dist+=dd;truth.pop(j)
  assert [m['tp'],m['fp'],m['fn']]==[tp,len(picks)-tp,len(truth)]
  for k,v in [('precision',tp/len(picks) if picks else None),('recall',tp/len(a['truth']) if a['truth'] else None),('meanError',dist/tp if tp else None)]:
   assert m[k] is None if v is None else abs(m[k]-v)<1e-10
assert len(D)==30
print('24 archive +6 fresh scenes, 40560 response points verified via SciPy correlate/uniform filter/eigenvalue; NMS coverage and truth matching recomputed; max absolute error',mx)
