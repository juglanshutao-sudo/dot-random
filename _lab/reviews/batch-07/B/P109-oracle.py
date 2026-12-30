import math,json,subprocess,itertools
from pathlib import Path
import numpy as np
from scipy.integrate import simpson,trapezoid
F={'square':(lambda x:x*x,1/3),'quartic':(lambda x:x**4,1/5),'exp':(np.exp,math.expm1(1)),'sin':(lambda x:np.sin(np.pi*x),2/math.pi),'cusp':(lambda x:x**1.5,2/5),'kink':(lambda x:abs(x-1/3),5/18)}
rows=json.loads(Path('evidence/experiment.json').read_text())
assert len(rows)==54
maxerr=0
def check(row):
 global maxerr
 n,k=row['n'],row['k'];f,exact=F[k];x=np.arange(n+1)/n;y=f(x);a=trapezoid(y,dx=1/n);b=simpson(y,dx=1/n)
 for i,j in [('trap',a),('simpson',b),('exact',exact),('et',abs(a-exact)),('es',abs(b-exact))]:
  err=abs(row[i]-j);maxerr=max(err,maxerr);assert err<1e-12,(k,n,i,err)
 assert row['calls']==n+1 and max(abs(np.array(row['y'])-y))<2e-14
for r in rows:check(r)
cases=list(itertools.product(F,[2,6,10,100,4096]))
js="""const M=require('./model');let x=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(x.map(([k,n])=>({k,...M.integrate(k,n)}))))"""
out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for r in out:check(r)
print(len(rows),'experiment rows plus',len(cases),'even-n boundary cases verified against SciPy integrate/analytic exact, max absolute',maxerr)
for k in F:
 r={q['n']:q for q in rows if q['k']==k};a,b=r[64],r[128]
 slope=lambda x,y:math.log2(x/y)if x>1e-14 and y>1e-14 else None
 print(k,slope(a['et'],b['et']),slope(a['es'],b['es']))
