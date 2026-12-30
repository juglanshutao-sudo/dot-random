import json,numpy as np
from pathlib import Path
from scipy.linalg import eigh_tridiagonal
def calc(N,m,r,steps):
 # independently diagonalize tridiagonal discrete Laplacian, select input sine vector and propagate all eigenmodes
 E,Q=eigh_tridiagonal(np.full(N,-2.),np.ones(N-1));u=np.sin(np.arange(1,N+1)*m*np.pi/(N+1));coeff=Q.T@u
 z=-r*E;B=1/(1+z);C=(1-z/2)/(1+z/2);expected=[]
 for j in range(steps+1):
  expected.append([Q@(coeff*B**j),Q@(coeff*C**j),Q@(coeff*np.exp(-j*z))])
 Z=4*r*np.sin(m*np.pi/(2*(N+1)))**2
 return Z,1/(1+Z),(1-Z/2)/(1+Z/2),u,expected
def check(a):
 z,gB,gC,u,expected=calc(*(a[k]for k in ['N','m','r','steps']))
 assert np.allclose([z,gB,gC],[a['z'],a['gB'],a['gC']],rtol=1e-12,atol=1e-13)
 for j,(q,exp) in enumerate(zip(a['data'],expected)):
  assert q['step']==j
  for k,x,p in zip(['be','cn','exact'],exp,['b','c','e']):
   assert np.allclose(x,q[k],rtol=5e-10,atol=3e-13)
   assert abs(np.dot(x,u)/np.dot(u,u)-q[p])<2e-12
 assert abs(a['errB']-max(abs(expected[-1][0]-expected[-1][2])))<2e-12
 assert abs(a['errC']-max(abs(expected[-1][1]-expected[-1][2])))<2e-12
if __name__=='__main__':
 a=json.load(open('evidence/experiment.json'))
 for q in a:check(q)
 print('PASS',len(a),'archived time histories via independent discrete Laplacian eigenbasis, every nodal field/projection/error')
