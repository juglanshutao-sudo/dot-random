import gzip,json,hashlib,numpy as np
from pathlib import Path
def points(P,a,U):
 P=np.array(P,float);T=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**a)];t0,t1,t2,t3=T;L=t2-t1;u=np.array(U)[:,None]
 # Hermite basis with nonuniform Catmull-Rom endpoint tangents, independent of author's repeated lerps.
 m1=L*((P[1]-P[0])/(t1-t0)-(P[2]-P[0])/(t2-t0)+(P[2]-P[1])/(t2-t1))
 m2=L*((P[2]-P[1])/(t2-t1)-(P[3]-P[1])/(t3-t1)+(P[3]-P[2])/(t3-t2))
 return (2*u**3-3*u*u+1)*P[1]+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*P[2]+(u**3-u*u)*m2
def check(q):
 n,a=q['n'],q['a'];U=np.linspace(0,1,513);dmax=oMax=eMax=0
 for i,row in enumerate(q['rows']):
  P=np.array(q['p'][i:i+4]);dense=points(P,a,U);coarse=points(P,a,np.linspace(0,1,n+1))
  assert np.allclose(dense,row['dense'],atol=3e-11,rtol=1e-11)and np.allclose(coarse,row['coarse'],atol=3e-11,rtol=1e-11)
  A=P[1];B=P[2];v=B-A;l=np.linalg.norm(v);t=(dense-A)@v/l**2
  dmax=max(dmax,np.linalg.norm(dense-A-np.clip(t,0,1)[:,None]*v,axis=1).max())
  oMax=max(oMax,np.maximum(0,np.maximum(-t,t-1)).max()*l)
  approx=np.column_stack([np.interp(U,np.linspace(0,1,n+1),coarse[:,i])for i in range(2)])
  eMax=max(eMax,np.linalg.norm(dense-approx,axis=1).max())
 assert np.allclose([dmax,oMax,eMax],[q['maxDev'],q['maxOver'],q['maxSample']],atol=4e-11,rtol=1e-11)
if __name__=='__main__':
 raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw-sha256.txt').read_text().strip()
 r=json.loads(raw)
 for q in r:check(q)
 print('PASS',len(r),'archived curve configs, Hermite tangent polynomial vs repeated interpolation every point and max metrics')
