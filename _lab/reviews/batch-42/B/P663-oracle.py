import numpy as np,math,gzip,json,hashlib
from scipy.signal import correlate2d
def ref(deg,width,noise,seed):
 n=40;t=math.radians(deg);co,si=math.cos(t),math.sin(t);Y,X=np.indices((n,n));dist=(X-19.5)*co+(Y-19.5)*si-.23
 u=[];state=seed
 for _ in range(n*n):state=(1664525*state+1013904223)%2**32;u.append(state/2**32)
 a=128+90*np.tanh(dist/width)+noise*(2*np.reshape(u,(n,n))-1);q=np.abs(dist[1:-1,1:-1])<=1.5;idx=np.arange(n*n).reshape(n,n)[1:-1,1:-1][q]
 def calc(w):
  # cross-correlate 3×3 matrix directly, independently from index loop.
  K=np.outer(w,[-1,0,1])/(2*sum(w));gx=correlate2d(a,K,mode='valid')[q];gy=correlate2d(a,K.T,mode='valid')[q];mag=np.hypot(gx,gy);err=np.abs(np.degrees(np.arctan2(gy*co-gx*si,gx*co+gy*si)));good=mag>=1e-9;E=sorted(err[good]);samples=[[int(i),float(x),float(y),float(e)if g else None]for i,x,y,e,g in zip(idx,gx,gy,err,good)]
  return dict(samples=samples,mean=float(np.mean(E)),p95=float(E[math.ceil(.95*len(E))-1]),max=float(E[-1]),zero=int(np.sum(~good)))
 return dict(a=a.ravel().tolist(),dist=dist.ravel().tolist(),sobel=calc([1,2,1]),scharr=calc([3,10,3]))
def check(r):
 ex=ref(r['deg'],r['width'],r['noise'],r['seed']);assert np.allclose(r['a'],ex['a'],atol=1e-12)and np.allclose(r['dist'],ex['dist'],atol=1e-12)
 for k in ['sobel','scharr']:
  a,b=r[k],ex[k];assert a['zero']==b['zero']
  for j in ['mean','p95','max']:assert abs(a[j]-b[j])<1e-10
  assert len(a['samples'])==len(b['samples'])
  for u,v in zip(a['samples'],b['samples']):assert u[0]==v[0] and all(abs(x-y)<1e-10 if x is not None and y is not None else x==y for x,y in zip(u[1:],v[1:]))
if __name__=='__main__':
 raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw-sha256.txt').read().split()[0];rs=json.loads(raw);assert len(rs)==96
 for r in rs:check(r)
 print('PASS 96 archived synthetic edge experiments, independent LCG + vector field ground truth, scipy 2D kernel correlation and angular errors every sample/summary, raw SHA')
