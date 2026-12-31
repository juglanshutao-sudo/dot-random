import numpy as np,json,gzip
from scipy.ndimage import convolve
ds=json.loads(gzip.open('evidence/raw.json.gz').read());better=worse=tie=0;maxerr=0
for d in ds:
 n=d['n'];raw=np.array(d['raw']).reshape(n,n);truth=np.array(d['truth']).reshape(n,n,3)
 y,x=np.mgrid[:n,:n];c=(x%2+y%2);k=np.ones((3,3));out=[]
 for j in range(3):
  mask=c==j
  q=convolve(raw*mask,k,mode='constant')/convolve(mask.astype(float),k,mode='constant')
  out.append(np.where(mask,raw,q))
 linear=np.stack(out,-1);edge=linear.copy()
 h=raw[1:-1,:-2]-raw[1:-1,2:];v=raw[:-2,1:-1]-raw[2:,1:-1];redblue=c[1:-1,1:-1]!=1
 target=edge[1:-1,1:-1,1];hm=redblue&(abs(h)<abs(v));vm=redblue&(abs(v)<abs(h))
 target[hm]=((raw[1:-1,:-2]+raw[1:-1,2:])/2)[hm];target[vm]=((raw[:-2,1:-1]+raw[2:,1:-1])/2)[vm]
 for j,(name,a) in enumerate([('linear',linear),('edge',edge)]):
  er=np.max(abs(a-np.array(d[name]).reshape(n,n,3)));maxerr=max(maxerr,er);assert er<1e-10
  E=a-truth;m=np.mean(E**2);C=np.mean((E[:,:,0]-E[:,:,1])**2+(E[:,:,2]-E[:,:,1])**2)/2
  assert abs(m-d['metrics'][j]['mse'])<1e-8 and abs(C-d['metrics'][j]['chroma'])<1e-8
  assert np.array_equal(np.take_along_axis(a,c[:,:,None],axis=2).squeeze(),raw)
 diff=d['metrics'][1]['mse']-d['metrics'][0]['mse'];better+=diff<-1e-8;worse+=diff>1e-8;tie+=abs(diff)<=1e-8
print(len(ds),'cases; max abs error',maxerr,'edge better',better,'worse',worse,'tie',tie)
assert better>0 and worse>0
