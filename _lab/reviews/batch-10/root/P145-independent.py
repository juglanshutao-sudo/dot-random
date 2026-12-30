from pathlib import Path
import csv,sys,math,cmath
import mpmath as mp
mp.mp.dps=70
rows=list(csv.DictReader((Path(sys.argv[1])/'evidence/experiment.csv').open()));assert len(rows)==270
fns={'sin':(math.sin,cmath.sin,mp.cos),'exp':(math.exp,cmath.exp,mp.exp),'poly':(lambda x:x*x*x-2*x+1,lambda z:z**3-2*z+1,lambda x:3*x*x-2)}
csmax=0;collapse=0;best={}
for r in rows:
 x,h=float(r['x']),float(r['h']);f,z,d=fns[r['function']];true=float(d(mp.mpf(x)));exact=float(r['analytic']);cs=z(complex(x,h)).imag/h
 assert math.isclose(exact,true,rel_tol=5e-15,abs_tol=5e-15)
 csmax=max(csmax,abs(float(r['complex'])-cs))
 assert math.isclose(float(r['complex']),cs,rel_tol=5e-15,abs_tol=5e-15)
 # IEEE libm differences in real values may be amplified by /h. Compare
 # numerators against conservative ulp-scale bound, never assert tiny-h bit match.
 for key,ref,den in [('forward',f(x+h)-f(x),h),('central',f(x+h)-f(x-h),2*h)]:
  tol=32*math.ulp(max(1,abs(f(x+h)),abs(f(x)),abs(f(x-h))))
  assert abs(float(r[key])*den-ref)<=tol
 for k in ('forward','central','complex'):assert math.isclose(float(r[k+'_error']),abs(float(r[k])-exact),rel_tol=2e-15,abs_tol=1e-16)
 assert (x+h==x)==(r['collapsed']=='true')
 collapse+=x+h==x
 q=best.setdefault((r['function'],x),[float('inf')]*3)
 for i,k in enumerate(('forward','central','complex')):q[i]=min(q[i],float(r[k+'_error']))
assert len(best)==9 and all(q[2]<=min(q[:2]) for q in best.values())
print(f'270 rows, 9 function/point groups, {collapse} collapsed steps, cmath max complex derivative difference {csmax:.3g}; high-precision reference and numerator checks match')
