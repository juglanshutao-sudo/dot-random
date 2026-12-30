import json,numpy as np
r=json.load(open('evidence/raw.json'))
def area(p):return abs(np.sum(p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1)))/2
def bezier(p,t):
 a=(np.roll(p,1,axis=0)+p)/2;c=(np.roll(p,-1,axis=0)+p)/2
 return ((1-t[:,None,None])**2*a[None,:,:]+2*t[:,None,None]*(1-t[:,None,None])*p[None,:,:]+t[:,None,None]**2*c[None,:,:])
def dist(A,B):
 C=np.roll(B,-1,axis=0)-B;d=(C*C).sum(1);v=A[:,None,:]-B[None,:,:];t=np.clip((v*C[None,:,:]).sum(2)/d[None,:],0,1);return np.sqrt(((v-t[:,:,None]*C[None,:,:])**2).sum(2).min(1).max())
for c in r:
 p=np.array(c['p']);a=(np.roll(p,1,axis=0)+p)/2;b=(p+np.roll(p,-1,axis=0))/2
 ref=bezier(p,np.arange(32)/32).transpose(1,0,2).reshape(-1,2)
 # 3pt Gauss Legendre integrates polynomial determinant exactly (different quadrature from Simpson).
 x,w=np.polynomial.legendre.leggauss(3);t=(x+1)/2;v=bezier(p,t);der=2*(1-t[:,None,None])*(p-a)+2*t[:,None,None]*(b-p)
 exact=abs(np.sum(w[:,None]*(v[:,:,0]*der[:,:,1]-v[:,:,1]*der[:,:,0])))/4
 for q in c['rows']:
  assert len(p)==q['vertices'] and abs(area(p)-q['area'])<1e-12 and abs(exact-q['target'])<1e-12
  assert abs(dist(ref,p)-q['gap1'])<1e-12 and abs(dist(p,ref)-q['gap2'])<1e-12
  z=np.roll(p,-1,axis=0);p=np.stack((.75*p+.25*z,.25*p+.75*z),axis=1).reshape(-1,2)
print('PASS 56 states, independent Bezier span + Gauss quadrature and vectorized closest-segment proxy')
for j in [0,2,4,6]:print(j,'mean abs area error',np.mean([c['rows'][j]['err'] for c in r]),'mean distance proxy',np.mean([c['rows'][j]['gap'] for c in r]))
