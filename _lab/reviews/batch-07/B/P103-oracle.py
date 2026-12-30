from pathlib import Path
import json,math
import numpy as np
from numpy.polynomial import Polynomial
rows=json.loads(Path('evidence/experiment.json').read_text())['rows']
assert len(rows)==2592
P={'linear':Polynomial([0,1]),'cubic':Polynomial([0,0,3,-2]),'quintic':Polynomial([0,0,0,10,-15,6])}
def lattice(s):
 out=[]
 for i in range(25):
  s=(s*1664525+1013904223)%2**32;out.append(s/2**32)
 return np.array(out).reshape((5,5))
# Independent finite difference coefficient construction via exact polynomial monomial moment system.
def coefficients(order,n,sgn):
 x=np.arange(n)*sgn;A=np.array([x.astype(float)**i for i in range(n)]);b=np.zeros(n);b[order]=math.factorial(order)
 return np.linalg.solve(A,b)
weights={(o,s):coefficients(o,o+2,s)for o in [1,2]for s in [-1,1]}
err=0;fd_err=0;maxima={}
for r in rows:
 g=lattice(r['seed']);p=P[r['mode']];k,j,t,h=r['k'],r['j'],r['t'],r['h']
 if r['axis']=='y':g=g.T
 # Independently construct 1D restriction by dot interpolation weights at tangential parameter,
 # then evaluate polynomial and symbolic derivatives on either adjacent cell.
 a=np.array([1-p(t),p(t)])@g[j:j+2,k-1:k+2]
 L=Polynomial([a[0]])+(a[1]-a[0])*p;R=Polynomial([a[1]])+(a[2]-a[1])*p
 expected={}
 for order in (1,2):
  l=L.deriv(order)(1);rr=R.deriv(order)(0)
  fl=weights[order,-1]@L(1-h*np.arange(order+2))/h**order
  fr=weights[order,1]@R(h*np.arange(order+2))/h**order
  for key,v in [(f'l{order}',l),(f'r{order}',rr),(f'jump{order}',abs(rr-l)),(f'fdL{order}',fl),(f'fdR{order}',fr),(f'fdJump{order}',abs(fr-fl))]:
   delta=abs(v-r[key])
   if key.startswith('fd'):fd_err=max(fd_err,delta);assert delta<5e-8,(r,key,delta)
   else:err=max(err,delta);assert delta<1e-12,(r,key,delta)
  maxima.setdefault(r['mode'],[0,0]);maxima[r['mode']][order-1]=max(maxima[r['mode']][order-1],abs(rr-l))
print(len(rows),'rows polynomial symbolic derivative & independent finite differences; exact max discrepancy',err,'FD discrepancy',fd_err,'analytic max jumps',maxima)
