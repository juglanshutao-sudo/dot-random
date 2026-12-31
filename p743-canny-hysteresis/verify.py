import json,gzip,hashlib,numpy as np
from scipy.ndimage import correlate,label
raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw-sha256.txt').read().split()[0]
data=json.loads(raw);mx=0
B=np.array([1,4,6,4,1],dtype=float);G=np.outer(B,B)/256
X=np.array([[-1,0,1],[-2,0,2],[-1,0,1]],float)/(8*255)
for d in data:
 im=np.asarray(d['image'],float).reshape(40,40);smooth=correlate(im,G,mode='constant');smooth[:2,:]=smooth[-2:,:]=smooth[:,:2]=smooth[:,-2:]=0
 gx=correlate(smooth,X,mode='constant');gy=correlate(smooth,X.T,mode='constant')
 for a in [gx,gy]:a[:3,:]=a[-3:,:]=a[:,:3]=a[:,-3:]=0
 for key,v in [('smooth',smooth),('gx',gx),('gy',gy)]:
  de=np.max(np.abs(v-np.array(d[key]).reshape(40,40)));mx=max(mx,de);assert de<1e-12
 # robust independent direction and comparison; integer Sobel numerators exact
 nms=np.array(d['nms']).reshape(40,40);n_ref=np.zeros_like(nms);dx=np.rint(gx*(8*255*256)).astype(np.int64);dy=np.rint(gy*(8*255*256)).astype(np.int64);sq=dx*dx+dy*dy
 for y in range(4,36):
  for x in range(4,36):
   if sq[y,x]==0:continue
   ang=(np.degrees(np.arctan2(dy[y,x],dx[y,x]))+180)%180
   u,v=[(0,1),(1,1),(1,0),(1,-1)][int((ang+22.5)//45)%4]
   # JS uses floating squared gradients, allow mathematically exact ties to differ at roundoff
   if sq[y,x]>=sq[y-u,x-v] and sq[y,x]>sq[y+u,x+v]:n_ref[y,x]=np.sqrt(sq[y,x])/(8*255*256)
 assert np.max(np.abs(n_ref-nms))<1e-12
 weak=(nms>=d['low'])&(nms>0);strong=(nms>=d['high'])&(nms>0);labels,n=label(weak,structure=np.ones((3,3),int));selected=np.unique(labels[strong]);ref=np.isin(labels,selected)&(labels>0)
 assert np.array_equal(strong,np.array(d['highMask']).reshape(40,40))
 assert np.array_equal(ref,np.array(d['linked']).reshape(40,40))
print(len(data),'independent SciPy smoothing/Sobel, integer NMS check (exact ties), connected-components hysteresis; max numeric error',mx)
