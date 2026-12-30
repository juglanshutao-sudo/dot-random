import sys,json,math,subprocess,itertools
from pathlib import Path
from scipy.integrate import quad,simpson,trapezoid
import numpy as np
p=Path(sys.argv[1]);names=['square','quartic','exp','sin','cusp','kink']
f={'square':lambda x:x*x,'quartic':lambda x:x**4,'exp':np.exp,'sin':lambda x:np.sin(np.pi*x),'cusp':lambda x:x**1.5,'kink':lambda x:abs(x-1/3)}
def independent(k,n):
 fn=f[k];x=np.linspace(0,1,n+1);v=fn(x)
 exact=quad(fn,0,1,points=[1/3] if k=='kink' else None,epsabs=1e-13,epsrel=1e-13)[0]
 t=trapezoid(v,x=x);s=simpson(v,x=x)
 return dict(exact=exact,trap=t,simpson=s,et=abs(t-exact),es=abs(s-exact),calls=n+1,y=v)
worst=0
def check(k,n,d):
 global worst
 ref=independent(k,n)
 for key in ['exact','trap','simpson','et','es','y']:
  a=np.asarray(ref[key]);b=np.asarray(d[key]);delta=np.max(abs(a-b));worst=max(worst,float(delta));assert np.allclose(a,b,rtol=2e-13,atol=2e-13),(k,n,key,delta)
 assert d['n']==n and d['calls']==n+1
arc=json.loads((p/'evidence/experiment.json').read_text());assert len(arc)==54
for d in arc:check(d['k'],d['n'],d)
cases=list(itertools.product(names,[2,6,10,30,96,510,2048,4096]))
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>m.integrate(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for (k,n),d in zip(cases,out):check(k,n,d)
for k in names:
 a,b=[next(x for x in arc if x['k']==k and x['n']==n) for n in [64,128]]
 def slope(i):return math.log2(a[i]/b[i]) if min(a[i],b[i])>1e-14 else None
 print(k,'trap observed order',slope('et'),'simpson observed order',slope('es'))
print(len(arc),'archived+',len(cases),'extra independent SciPy measured quadrature, analytic integral checked via adaptive integration; max absolute error',worst)
