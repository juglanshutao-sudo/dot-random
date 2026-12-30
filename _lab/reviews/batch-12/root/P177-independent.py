from pathlib import Path
import sys,csv,math,numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve_triangular
r=Path(sys.argv[1]);rows=list(csv.DictReader((r/'evidence/experiment.csv').open()))
assert len(rows)==36 
for a in rows:
 N=int(a['N']);n=N-1;h=1/N;grid=np.arange(1,N);exact=np.sin(np.pi*grid/N);exact=np.outer(exact,exact).ravel();b=2*np.pi**2*exact*h*h
 T=sparse.diags([-1,-1],[1,-1],shape=(n,n),format='csr')
 A=(4*sparse.eye(n*n)+sparse.kron(T,sparse.eye(n))+sparse.kron(sparse.eye(n),T)).tocsr()
 lower=sparse.tril(A).tocsr();upper=sparse.triu(A,k=1).tocsr()
 if a['initial']=='zero':u=np.zeros(n*n)
 elif a['initial']=='warm':u=.7*exact
 else:u=np.array([.5*(-1)**(i+j) for j in grid for i in grid])
 error=lambda u:np.max(np.abs(u-exact));res=lambda u:np.max(np.abs(A@u-b))/h**2
 s=0
 while res(u)>float(a['tol']) and s<50000:
  if a['method']=='jacobi':u=u+(b-A@u)/4
  else:u=spsolve_triangular(lower,b-upper@u,lower=True)
  s+=1
 assert s==int(a['sweeps']) and int(a['updates'])==s*n*n and a['converged']=='true',(a,s)
 assert abs(res(u)-float(a['residual']))<2e-10 and abs(error(u)-float(a['error']))<1e-12,(a,res(u),error(u))
 # Discrete sine eigenmode exact solution of the central difference operator.
 discrete=(2*np.pi**2*h*h/(4-4*np.cos(np.pi/N)))*exact
 assert np.max(np.abs(A@discrete-b))<1e-13
 assert np.max(np.abs(u-discrete))<=2*float(a['tol'])
print('36 runs independent sparse correction/Jacobi and triangular GS; exact sweeps, work count, errors, residuals, discrete sine eigenmode comparison PASS')
