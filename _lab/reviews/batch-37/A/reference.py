import numpy as np,itertools,math
from scipy.linalg import eigh_tridiagonal
from fractions import Fraction as F
def heat_spectrum(u,r,steps,method):
 n=len(u);eig,vec=eigh_tridiagonal(np.full(n,-2.),np.ones(n-1));lam=r*eig
 if method=='BE':amp=1/(1-lam)
 elif method=='CN':amp=(1+lam/2)/(1-lam/2)
 else:amp=1+lam
 return vec@((amp**steps)*(vec.T@np.array(u)))
def set_cover(n,sets,weights):
 best=math.inf;ans=[]
 for s in range(1<<len(sets)):
  mask=0;cost=0
  for i in range(len(sets)):
   if s>>i&1:mask|=sets[i];cost+=weights[i]
  if mask==(1<<n)-1:
   if cost<best:best=cost;ans=[s]
   elif cost==best:ans.append(s)
 return best,ans
def soddy(k):return sum(k)+2*math.sqrt(sum(a*b for a,b in itertools.combinations(k,2)))
