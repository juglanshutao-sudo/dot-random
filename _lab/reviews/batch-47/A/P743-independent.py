import sys,hashlib,json,subprocess,gzip,math
from pathlib import Path
import numpy as np
from scipy.ndimage import convolve,binary_propagation
from scipy.spatial.distance import cdist
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
data=json.loads(raw);assert len(data)==27
new=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify([['step',.03,.14],['circle',.08,.24],['slant',.1,.16],['step',0,.35]].map(v=>m.experiment(...v))))",str((p/'core.js').resolve())]))
N=40;Y,X=np.mgrid[0:N,0:N];C=19.5
def signed(shape,x,y):
 if shape=='step':return x-C
 if shape=='circle':return 12-np.hypot(x-C,y-C)
 return (x-C-.6*(y-C))/math.sqrt(1.36)
def orig(shape,noise):
 coverage=np.zeros((N,N))
 for dy in [-.375,-.125,.125,.375]:
  for dx in [-.375,-.125,.125,.375]:coverage+=signed(shape,X+dx,Y+dy)>=0
 seed=743;vals=[]
 for _ in range(N*N):seed=(1664525*seed+1013904223)&0xffffffff;vals.append(seed/2**32*2-1)
 contrast=.18+.62*(.5+.5*np.cos((Y-5)*np.pi/30))
 return np.floor(255*np.clip(.12+contrast*coverage/16+noise*np.array(vals).reshape(N,N),0,1)+.5)
def clear(A,b):A[:b,:]=A[-b:,:]=A[:,:b]=A[:,-b:]=0;return A
K=np.outer([1,4,6,4,1],[1,4,6,4,1]);Gx=np.array([[1,0,-1],[2,0,-2],[1,0,-1]])
maxerr=0;ties=0
for d in data+new:
 im=orig(d['shape'],d['noise']);assert np.array_equal(im.ravel(),d['image'])
 sm=clear(convolve(im,K,mode='constant'),2)
 gx=clear(convolve(sm,Gx,mode='constant'),3);gy=clear(convolve(sm,Gx.T,mode='constant'),3)
 for a,name,scale in [(sm,'smooth',256),(gx,'gx',256*8*255),(gy,'gy',256*8*255)]:
  err=float(np.max(np.abs(a.ravel()/scale-d[name])));maxerr=max(maxerr,err);assert err<1e-12
 A=gx.astype(np.int64)**2+gy.astype(np.int64)**2;ref=np.zeros((N,N));nms=np.array(d['nms']).reshape(N,N)
 # compare integer squared magnitude on quantized closest orientation.
 for y in range(4,36):
  for x in range(4,36):
   if A[y,x]==0:continue
   angle=math.atan2(gy[y,x],gx[y,x])*180/math.pi%180
   dy,dx=[(0,1),(1,1),(1,0),(1,-1)][int((angle+22.5)//45)%4]
   prev=A[y-dy,x-dx];nxt=A[y+dy,x+dx]
   expected=math.sqrt(A[y,x])/(256*8*255) if A[y,x]>=prev and A[y,x]>nxt else 0
   if abs(nms[y,x]-expected)>1e-12:
    raise AssertionError(('exact integer NMS mismatch',d['shape'],y,x,nms[y,x],expected))
 strong=(nms>=d['high'])&(nms>0);weak=(nms>=d['low'])&(nms>0)
 linked=binary_propagation(strong,mask=weak,structure=np.ones((3,3),bool))
 for mask,key,mkey in [(strong,'highMask','highMetrics'),(linked,'linked','linkedMetrics')]:
  assert np.array_equal(mask.ravel(),d[key])
  yy,xx=np.where(mask);count=len(xx);near=int(np.sum(np.abs(signed(d['shape'],xx,yy))<=1.5));truth=np.array(d['truth'])
  cov=np.sum(np.min(cdist(truth,np.column_stack([xx,yy])),axis=1)<=1.5)/len(truth) if count else 0
  m=d[mkey];assert [m['count'],m['near'],m['far']]==[count,near,count-near] and abs(m['coverage']-cov)<1e-12
  assert m['precision'] is None if not count else abs(m['precision']-near/count)<1e-12
print(len(data),'archive +',len(new),'fresh; independent integer convolution, source regeneration, binary propagation and distance metrics; roundoff-only NMS ties',ties,'max stage difference',maxerr)
better=sum(e['linkedMetrics']['coverage']>e['highMetrics']['coverage'] for e in data)
empty=sum(e['highMetrics']['count']==0 for e in data)
far=sum(e['linkedMetrics']['far']>e['highMetrics']['far'] for e in data)
assert (better,empty,far)==(23,4,1)
assert all(all(a<=b for a,b in zip(e['highMask'],e['linked'])) for e in data)
print('archive aggregate verified: 23 coverage gains, 4 empty strong+linked, 1 additional off-target scene')
