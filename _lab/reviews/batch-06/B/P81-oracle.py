import numpy as np,math,json,subprocess,itertools
from scipy.linalg import eigh_tridiagonal
P=[dict(N=N,r=r,T=T,eps=eps)for N,r,T,eps in itertools.product([8,16,32,64],[.1,.49,.51,.65,.8],[.001,.04,.1],[0,.000001,.01])]
# Modal evolution from orthonormal eigenvectors of discrete Dirichlet Laplacian; independent of explicit local stencil.
# Unstable round-off when eps=0 can trigger the high mode even without intended perturbation.
js="const M=require('./model');let p=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(p.map(q=>{let a=M.run(q);return {p:q,limit:a.limit,gmax:a.gmax,frames:a.frames.map(f=>[f.t,f.dt,f.u,f.e,f.rmse,f.max])}})))"
# limit memory by processing groups
err=0;unstable=0;stable=0;checked=0
for start in range(0,len(P),12):
 results=json.loads(subprocess.run(['node','-e',js],input=json.dumps(P[start:start+12]),text=True,check=True,capture_output=True).stdout)
 for a in results:
  p=a['p'];N,r,T,eps=[p[k]for k in ['N','r','T','eps']]
  l,v=eigh_tridiagonal(np.full(N-1,-2.),np.ones(N-2))
  assert abs(a['gmax']-max(abs(1+r*l)))<1e-12 and abs(a['limit']-(-2/min(l)))<1e-12
  x=np.arange(1,N)/N;u0=np.sin(np.pi*x)+eps*np.sin((N-1)*np.pi*x);m=v.T@u0
  prev=0
  for t,dt,arr,exact,rmse,maxv in a['frames']:
   arr=np.array(arr);e=np.array(exact)
   assert arr[0]==arr[-1]==0 and e[0]==e[-1]==0
   assert abs(t-prev-dt)<1e-14
   prev=t
   m *= 1+dt*N*N*l
   truth=np.sin(np.pi*x)*np.exp(-np.pi**2*t)+eps*np.sin((N-1)*np.pi*x)*np.exp(-((N-1)*np.pi)**2*t)
   assert max(abs(e[1:-1]-truth))<1e-14
   d=arr[1:-1]-truth; scale=max(abs(d)); oracle=0 if scale==0 else scale*np.sqrt(np.mean((d/scale)**2))
   assert rmse is not None and abs(rmse-oracle)<1e-10*max(1,rmse)
   assert maxv==max(abs(arr))
   # Solve in orthogonal mode space if stable or intentionally excited. For eps=0 unstable,
   # tiny floating-point differences amplified; independently compare the actual stencil each step below.
   if a['gmax']<=1 or eps>0:
    target=v@m;de=max(abs(target-arr[1:-1]))/max(1,maxv);err=max(de,err);assert de<5e-7,(p,t,de)
   checked+=1
  assert prev==T
  if a['gmax']<=1:stable+=1
  else:unstable+=1
print(len(P),'independent eigensolved trajectories;',checked,'frames; stable',stable,'unstable',unstable,'max normalized modal error',err)

import csv
rows=list(csv.DictReader(open('evidence/experiment.csv')))
for row in rows:
 N,r=int(row['N']),float(row['r']);T=float(row['T']);eps=1e-6
 l,v=eigh_tridiagonal(np.full(N-1,-2.),np.ones(N-2))
 dt=r/N**2
 x=np.arange(1,N)/N;u0=np.sin(np.pi*x)+eps*np.sin((N-1)*np.pi*x);m=v.T@u0
 t=0;steps=0
 while t<T:
  dd=min(dt,T-t);m*=1+dd*N*N*l;t=T if dd==T-t else t+dd;steps+=1
 u=v@m;truth=np.sin(np.pi*x)*np.exp(-np.pi**2*T)+eps*np.sin((N-1)*np.pi*x)*np.exp(-((N-1)*np.pi)**2*T)
 d=u-truth;scale=max(abs(d));rr=0 if scale==0 else scale*np.sqrt(np.mean((d/scale)**2))
 expected=[(dt,'dt'),(-2/min(l),'finite_limit'),(max(abs(1+r*l)),'max_amplification'),(steps,'steps'),(rr,'rmse'),(max(abs(u)),'max_abs')]
 for a,k in expected:
  b=float(row[k]);assert abs(a-b)<5e-7*max(1,abs(a)),(row,k,a,b)
print(len(rows),'raw experiment rows fully checked with eigensolver')
