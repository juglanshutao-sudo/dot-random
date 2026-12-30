import sys,csv,json,subprocess,tempfile,ctypes as C
from pathlib import Path
import numpy as np
from scipy.sparse import diags,kronsum
from scipy.sparse.linalg import spsolve
p=Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as tmp:
 lib=Path(tmp)/'lib.so';subprocess.check_call(['cc','-shared','-fPIC','-O2',str(Path(__file__).with_name('P177-oracle.c')),'-lm','-o',str(lib)])
 fun=C.CDLL(str(lib)).solve;fun.argtypes=[C.c_int,C.c_int,C.c_int,C.c_double,C.c_int,np.ctypeslib.ndpointer(dtype=np.float64,flags='C'),C.POINTER(C.c_double),C.POINTER(C.c_double)];fun.restype=C.c_int
 rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==36
 cases=[[int(r['N']),r['method'],r['initial'],float(r['tol']),50000] for r in rows]+[[n,m,i,t,c] for n in [4,40] for m in ['jacobi','gs'] for i in ['zero','checker','warm'] for t,c in [(1e-10,1),(0.1,50000)]]
 js="const M=require('./model.js');let a=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(a.map(r=>M.run(...r))))"
 actual=json.loads(subprocess.check_output(['node','-e',js],cwd=p,input=json.dumps(cases),text=True));maxdiff=0; maxres=0
 for k,(case,r) in enumerate(zip(cases,actual)):
  n,m,i,t,cap=case;g=np.zeros((n-1)**2);res=C.c_double();e=C.c_double();s=fun(n,m=='gs',['zero','checker','warm'].index(i),t,cap,g,C.byref(res),C.byref(e))
  x=np.array(r['grid']).reshape(n+1,n+1);assert np.all(x[0]==0) and np.all(x[-1]==0) and np.all(x[:,0]==0) and np.all(x[:,-1]==0)
  assert s==r['sweeps'] and r['updates']==s*(n-1)**2 and (res.value<=t)==r['converged'],(case,r['sweeps'],s,res.value,r['residual'])
  delta=np.max(abs(g-x[1:-1,1:-1].ravel()));maxdiff=max(maxdiff,delta);assert delta<1e-10
  d=diags([-1,2,-1],[-1,0,1],shape=(n-1,n-1));A=kronsum(d,d)*n*n
  exact=np.outer(np.sin(np.pi*np.arange(1,n)/n),np.sin(np.pi*np.arange(1,n)/n)).ravel();f=2*np.pi**2*exact
  err=np.max(abs(x[1:-1,1:-1].ravel()-exact));res2=np.max(abs(A@x[1:-1,1:-1].ravel()-f))
  maxres=max(maxres,abs(res2-r['residual']));assert abs(res2-r['residual'])<1e-9 and abs(err-r['error'])<1e-12
  if r['converged']:
   target=spsolve(A.tocsr(),f);assert np.max(abs(target-g))<=t/8+1e-9
  if k<len(rows):
   row=rows[k];assert row['converged']==str(r['converged']).lower()
   for key in ['sweeps','updates','residual','error']:assert abs(float(row[key])-r[key])<1e-12
 print(len(rows),'archived +',len(cases)-len(rows),'boundary runs; max grid delta',maxdiff,'max sparse residual delta',maxres)
