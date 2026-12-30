import sys,json,subprocess,math,csv,itertools,cmath
from pathlib import Path
import mpmath as mp
p=Path(sys.argv[1]);arc=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(arc)==270
mp.mp.dps=90
func={'sin':mp.sin,'exp':mp.exp,'poly':lambda x:x**3-2*x+1}
deriv={'sin':mp.cos,'exp':mp.exp,'poly':lambda x:3*x*x-2}
cases=[dict(name=n,x=x) for n,x in itertools.product(func,[-1.2,.3,1.7,-3.,0.,3.,math.sqrt(2/3),math.pi/2])]
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>m.run(x))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
worst=0;examples=[]
for case,d in zip(cases,out):
 n,x=case['name'],case['x'];f=func[n];exact=float(deriv[n](mp.mpf(x)))
 # polynomial computation in JS involves several operations; tolerance a few ulps.
 assert abs(exact-d['exact'])<3e-14*max(1,abs(exact))
 assert len(d['rows'])==30
 for z in d['rows']:
  h=z['h'];X=mp.mpf(x);H=mp.mpf(h);Z=f(mp.mpc(X,H));expected=float(mp.im(Z)/H)
  assert abs(z['z']['r']-float(mp.re(Z)))<3e-14*max(1,abs(float(mp.re(Z))))
  assert abs(z['z']['i']-float(mp.im(Z)))<3e-14*max(h,abs(float(mp.im(Z))))
  delta=abs(z['cs']-expected);worst=max(worst,delta);assert delta<3e-14*max(1,abs(expected))
  # Independent exact function values at real floating input x±h before rounding.
  # Numerical implementations can differ by a few ulps; subtraction magnifies those differences by 1/h.
  v=[float(f(mp.mpf(y))) for y in [x+h,x,x-h]]
  scale=max(1,*map(abs,v));tol=32*math.ulp(scale)/h
  forward=(v[0]-v[1])/h;central=(v[0]-v[2])/(2*h)
  assert abs(z['forward']-forward)<=tol and abs(z['central']-central)<=tol
  assert z['collapsed']==(x+h==x)
  if x+h==x:assert z['forward']==0
  if x+h==x-h:assert z['central']==0
  for k in ['forward','central','cs']:assert abs(abs(z[k]-d['exact'])-z[k+'Error'])<1e-14*max(1,z[k+'Error'])
  if x in [-1.2,.3,1.7]:
   r=next(r for r in arc if r['function']==n and float(r['x'])==x and float(r['h'])==h)
   for key,vv in [('analytic',d['exact']),('forward',z['forward']),('central',z['central']),('complex',z['cs']),('forward_error',z['forwardError']),('central_error',z['centralError']),('complex_error',z['csError'])]:assert float(r[key])==vv
   assert (r['collapsed']=='true')==z['collapsed']
 for k in ['forward','central','cs']:
  b=min(d['rows'],key=lambda z:z[k+'Error']);assert b==d['best'][k]
 print(n,x,'best errors',*[d['best'][k][k+'Error'] for k in ['forward','central','cs']])
print('270 archived +',len(cases)*30-270,'extra rows, independent 90-digit analytic and complex evaluations; real floating rounding bound, max complex estimate abs',worst)
