import gzip,json,numpy as np
from scipy.fft import dctn,idctn
from scipy.linalg import hadamard
rows=json.load(gzip.open('evidence/raw.json.gz'));m=0
for z in rows:
 n=z['n'];a=np.array(z['a']).reshape(n,n);c=np.array(z['c']).reshape(n,n);s=np.array(z['s']).reshape(n,n)
 if z['t']=='dct':ref=dctn(a,norm='ortho');rr=idctn(s,norm='ortho')
 else:
  # Recursively build Haar orthogonal matrix via Kronecker products.
  b=np.ones((1,1))
  while b.shape[0]<n:
   k=b.shape[0]; b=np.vstack([np.kron(b,[1,1]),np.kron(np.eye(k),[1,-1])])/np.sqrt(2)
  ref=b@a@b.T;rr=b.T@s@b
 m=max(m,np.max(abs(ref-c)),np.max(abs(rr.ravel()-z['r'])))
 assert np.allclose(ref,c) and np.allclose(rr.ravel(),z['r'])
 assert np.isclose(np.mean(abs(rr-a)),z['mae'])
 assert np.isclose(np.mean((rr-a)**2),z['mse'])
 assert np.isclose(np.sum(s*s)/np.sum(ref*ref),z['energy'])
 assert np.count_nonzero(s)<=z['k']
 assert np.isclose(np.sum(s*s),np.sum(np.sort(ref.ravel()**2)[-z['k']:]))
print(len(rows),'independent coefficient/reconstruction/metric comparisons, max absolute',m)
