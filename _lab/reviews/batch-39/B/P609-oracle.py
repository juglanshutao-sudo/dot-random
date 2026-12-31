import json,numpy as np,math
from reference import biot_ring
def discrete(r,z,N):
 t=(np.arange(N,dtype=np.longdouble)+np.longdouble('.5'))*(2*np.pi/N);c=np.cos(t);s=np.sin(t)
 d=((r-c)**2+s*s+z*z)**np.longdouble('1.5')
 return np.array([np.sum(z*c/d),np.sum((1-r*c)/d),np.sum(z*s/d)],dtype=float)*2*np.pi/N
if __name__=='__main__':
 rows=json.load(open('evidence/experiment.json'));refs={}
 for a in rows:
  r,z,N=a['rho'],a['z'],a['N'];v=discrete(r,z,N);fine=discrete(r,z,16384)
  assert np.allclose(v,[a['br'],a['bz'],a['by']],rtol=1e-11,atol=1e-12)
  assert np.allclose(fine[:2],[a['refBr'],a['refBz']],rtol=1e-11,atol=1e-12)
  assert abs(np.linalg.norm(v[:2]-fine[:2])-a['diff'])<2e-12
  if (r,z)not in refs:refs[r,z]=biot_ring(r,z)
  assert np.allclose(fine[:2],refs[r,z],rtol=1e-10,atol=2e-12)
 print('PASS',len(rows),'archived discrete midpoint vector values via extended precision; independent continuous adaptive Biot-Savart quadrature',len(refs),'locations')
