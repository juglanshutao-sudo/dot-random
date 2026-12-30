from pathlib import Path
import numpy as np,json,csv
from numpy.polynomial.legendre import leggauss
R=json.loads(Path('evidence/raw.json').read_text());C=list(csv.DictReader(Path('evidence/metrics.csv').open()));assert len(R)==8 and len(C)==56
def cross(a,b):return a[...,0]*b[...,1]-a[...,1]*b[...,0]
def area(p):return abs(cross(p,np.roll(p,-1,axis=0)).sum())/2
def directed(P,Q):
 A=Q;B=np.roll(Q,-1,axis=0);AB=B-A;D=P[:,None,:]-A[None,:,:];norm=(AB*AB).sum(axis=1)
 t=np.clip(np.divide((D*AB).sum(axis=-1),norm,where=norm!=0,out=np.zeros(D.shape[:-1])),0,1)
 d=((D-t[...,None]*AB[None,:,:])**2).sum(axis=-1)
 return float(np.sqrt(d.min(axis=1).max()))
for idx,z in enumerate(R):
 P=np.asarray(z['p']);prev=np.roll(P,1,axis=0);nxt=np.roll(P,-1,axis=0);A=(prev+P)/2;B=P;D=(P+nxt)/2
 # Quadratic Bezier formulation using midpoint endpoints, independent of B-spline expression.
 t=np.arange(32)/32;u=t[None,:,None]
 ref=((1-u)**2*A[:,None,:]+2*(1-u)*u*B[:,None,:]+u*u*D[:,None,:]).reshape(-1,2)
 # 5-point Gauss-Legendre exactly integrates polynomial area integrand.
 x,w=leggauss(5);t=(x+1)/2;w=w/2;u=t[None,:,None]
 q=(1-u)**2*A[:,None,:]+2*(1-u)*u*B[:,None,:]+u*u*D[:,None,:]
 derivative=2*(1-u)*(B-A)[:,None,:]+2*u*(D-B)[:,None,:]
 target=abs(np.sum(cross(q,derivative)*w[None,:]))/2
 poly=P.copy()
 for n,row in enumerate(z['rows']):
  ar=area(poly);g1=directed(ref,poly);g2=directed(poly,ref)
  e=dict(n=n,vertices=len(poly),area=ar,target=target,err=abs(ar-target),gap1=g1,gap2=g2,gap=max(g1,g2))
  for k,v in e.items():assert abs(row[k]-v)<2e-12,(idx,n,k,row,v)
  c=C.pop(0);assert int(c['case'])==idx and int(c['iteration'])==n and int(c['vertices'])==len(poly)
  for k,v in [('polygon_area',ar),('spline_area',target),('abs_area_error',abs(ar-target)),('reference_to_poly_max',g1),('poly_to_reference_max',g2),('proxy',max(g1,g2))]:assert abs(float(c[k])-v)<2e-12
  if n<6:
   q=np.roll(poly,-1,axis=0);poly=np.stack((.75*poly+.25*q,.25*poly+.75*q),axis=1).reshape(-1,2)
assert not C
print('PASS 56 measured Chaikin polygons (8 shapes x7 iterations), midpoint quadratic Bezier reference and independent Gauss-Legendre exact area, vectorized two-sided sampled point-segment Hausdorff proxy and CSV parity')
