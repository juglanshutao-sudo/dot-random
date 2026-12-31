import sys,hashlib,json,subprocess,math,itertools
from pathlib import Path
import numpy as np
from scipy.sparse import diags,kron,eye
from scipy.sparse.linalg import spsolve
from scipy.interpolate import RegularGridInterpolator
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def oracle(h,m,n):
 G=np.linspace(0,1,n+1);U=np.zeros((n+1,n+1));k=m*math.pi
 U[n,:]=np.sin(k*G);U[n,-1]=0
 I=eye(n-1,format='csr');T=diags([-1,2,-1],[-1,0,1],shape=(n-1,n-1),format='csr',dtype=float)
 # Y row major, X column major, SPD system scaled by dx^2
 A=kron(I,T)+kron(T,I)/(h*h)
 b=np.zeros((n-1,n-1));b[-1,:]=U[n,1:-1]/h**2
 U[1:-1,1:-1]=spsolve(A.tocsc(),b.ravel()).reshape(n-1,n-1)
 exact=lambda x,y:np.sin(k*x)*np.sinh(k*h*y)/np.sinh(k*h)
 E=exact(G[None,:],G[:,None]);err=np.max(np.abs(E-U));f=RegularGridInterpolator((G,G),U)
 return exact,f,err
cases=[]
for h,m,n in itertools.product([.5,1.17,2],[1,2,3],[8,17,43,80]):
 x=[.193,.377,.713][m-1];y=[.263,.549,.821,.987][[8,17,43,80].index(n)]
 cases.append(dict(h=h,m=m,n=n,x=x,y=y))
cases.extend([dict(h=1,m=2,n=16,x=x,y=y) for x,y in [(0,0),(1,1),(0,.7),(.75,1),(.5,.7)]])
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))",str((p/'model.js').resolve()),json.dumps(cases)]));mx=0
for c,a in zip(cases,out):
 h,m,n,x,y=[c[k] for k in ['h','m','n','x','y']];exact,f,err=oracle(h,m,n)
 v=exact(x,y);w=f([[y,x]])[0]
 assert np.max(np.abs([v,w,abs(v-w),err]-np.array(a['values'])))<1e-11
 R=np.linspace(0,1,81);V=exact(x,R);W=f(np.column_stack([R,np.full(81,x)]));d=max(np.max(np.abs(V-a['series'][0])),np.max(np.abs(W-a['series'][1])));mx=max(mx,d);assert d<1e-11
 assert a['rows'][0][1]<1e-8
print(len(cases),'fresh full sparse FD solves with all 81 plotted points, bilinear queries, max global errors; max difference',mx)
import csv
from functools import lru_cache
cached=lru_cache(None)(oracle)
archive=list(csv.DictReader((p/'evidence/reference.csv').open()))
for r in archive:
 h,m,n,x,y=float(r['H']),int(r['m']),int(r['N']),float(r['x']),float(r['y']);e,f,err=cached(h,m,n);v=f([[y,x]])[0]
 assert abs(v-float(r['scipy_sparse_bilinear']))<1e-11 and abs(v-float(r['node_separated_discrete']))<1e-11
 assert abs(err-float(r['node_max_error']))<1e-11 and abs(abs(v-e(x,y))-float(r['selected_error']))<1e-11
print(len(archive),'archive sparse/closed-mode records and global/selected errors independently reproduced')
