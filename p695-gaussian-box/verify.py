import gzip,json,numpy as np
from scipy.ndimage import convolve,uniform_filter
rows=json.load(gzip.open('evidence/raw.json.gz'));m=0
for z in rows:
 n=z['n'];a=np.array(z['a'],dtype=float).reshape(n,n);w=np.array(z['k']['weights']);g=convolve(a,np.outer(w,w),mode='wrap');b=a.copy()
 for _ in range(3):b=uniform_filter(b,2*z['r']+1,mode='wrap')
 e=abs(g-b);m=max(m,np.max(abs(g.ravel()-z['gaussian'])),np.max(abs(b.ravel()-z['box'])))
 assert np.allclose(g.ravel(),z['gaussian']) and np.allclose(b.ravel(),z['box'])
 assert np.isclose(e.mean(),z['mae']) and np.isclose(e.max(),z['max']) and np.isclose((e*e).mean(),z['mse'])
 assert abs(np.sum(w*(np.arange(len(w))-(len(w)-1)//2)**2)-z['r']*(z['r']+1))<1e-10
print(len(rows),'independent full 2D Gaussian and SciPy uniform-filter references; max abs',m)
