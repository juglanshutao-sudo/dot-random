import csv,math,json,subprocess
import numpy as np
from scipy.sparse import diags,kron,eye,tril,triu
from scipy.sparse.linalg import factorized,spsolve
rows=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==36
cache={}
def system(N):
 if N in cache:return cache[N]
 n=N-1;x=np.arange(1,N)/N;exact=np.outer(np.sin(np.pi*x),np.sin(np.pi*x)).ravel();f=2*np.pi**2*exact
 T=diags([-1,2,-1],[-1,0,1],shape=(n,n),format='csc')
 A=(kron(eye(n),T)+kron(T,eye(n))).tocsc()
 L=tril(A,format='csc');U=triu(A,k=1,format='csr')
 solve=factorized(L);rhs=f/N**2
 discrete=spsolve(A,rhs);analytic=exact*(2*np.pi**2/N**2)/(8*np.sin(np.pi/(2*N))**2)
 assert np.max(abs(discrete-analytic))<1e-12
 cache[N]=(A,U,solve,exact,f,rhs,discrete)
 return cache[N]
maxr=0;maxe=0;maxs=0
for r in rows:
 N=int(r['N']);method=r['method'];initial=r['initial'];tol=float(r['tol'])
 A,U,solve,exact,f,rhs,discrete=system(N)
 n=N-1
 u=np.zeros((n,n)).ravel() if initial=='zero' else .7*exact if initial=='warm' else np.array([.5 if (i+j)%2==0 else -.5 for j in range(1,N)for i in range(1,N)])
 m0=np.max(abs(A@u*N**2-f));s=0
 while m0>tol and s<50000:
  if method=='jacobi':u=u+(rhs-A@u)/4
  else:u=solve(rhs-U@u)
  s+=1;m0=np.max(abs(A@u*N**2-f))
 error=np.max(abs(u-exact));rs=int(r['sweeps'])
 maxs=max(maxs,abs(s-rs));maxr=max(maxr,abs(m0-float(r['residual'])));maxe=max(maxe,abs(error-float(r['error'])))
 assert s==rs and r['converged']=='true' and int(r['updates'])==s*n*n and m0<=tol
 assert abs(m0-float(r['residual']))<1e-10 and abs(error-float(r['error']))<1e-12,(r,m0,error,s)
 # Iteration residual and discretization error are not identical.
 assert abs(np.max(abs(discrete-exact))-error)<tol*.2
print(len(rows),'raw Poisson sweeps independently sparse Jacobi / triangular GS; exact sweep counts, residual max difference',maxr,'continuum error max difference',maxe,'and exact discrete sine mode')
