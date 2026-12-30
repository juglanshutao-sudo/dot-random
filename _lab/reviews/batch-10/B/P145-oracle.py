import csv,math,cmath,collections
import mpmath as mp
mp.mp.dps=90
rows=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==270
F={'sin':(math.sin,math.cos,cmath.sin,mp.sin,mp.cos),'exp':(math.exp,math.exp,cmath.exp,mp.exp,mp.exp),'poly':(lambda x:x*x*x-2*x+1,lambda x:3*x*x-2,lambda z:z**3-2*z+1,lambda x:x**3-2*x+1,lambda x:3*x*x-2)}
groups=collections.defaultdict(list);max_complex=0;equal=0;max_normal=0
for r in rows:
 name=r['function'];x,h=float(r['x']),float(r['h']);f,d,z,mpf,mpd=F[name]
 analytic=d(x);ref=float(r['analytic']);assert abs(analytic-ref)<1e-14
 y0=f(x);yp=f(x+h);ym=f(x-h)
 fw=(yp-y0)/h;ce=(yp-ym)/(2*h);cs=z(complex(x,h)).imag/h
 # Independent library f eval may differ by a few binary64 ulp. Cancellation amplifies /h.
 for k,v,bound in [('forward',fw,8*(math.ulp(yp)+math.ulp(y0))/h),('central',ce,8*(math.ulp(yp)+math.ulp(ym))/(2*h)),('complex',cs,2e-13)]:
  actual=float(r[k]);err=abs(actual-v);equal+=actual==v;max_normal=max(max_normal,err/max(bound,1e-300));assert err<=bound+2e-14,(r,k,v,err,bound)
  assert abs(float(r[k+'_error'])-abs(actual-ref))<1e-14*max(1,abs(actual))
  if k=='complex':max_complex=max(err,max_complex)
 # independent 90-digit complex function at same real binary64 x and h, compare complex formula to high precision.
 X,H=mp.mpf(x),mp.mpf(h)
 true=mpd(X);want=mp.im(mpf(mp.mpc(X,H)))/H
 assert abs(float(want)-float(r['complex']))<2e-13
 assert r['collapsed']==str(x+h==x).lower()
 if x+h==x:assert float(r['forward'])==0
 groups[(name,x)].append(r)
for k,g in groups.items():
 best=[min(g,key=lambda r:float(r[v+'_error']))for v in ['forward','central','complex']]
 assert float(best[0]['h'])==1e-8 and float(best[1]['h'])in(1e-5,1e-6) and float(best[2]['complex_error'])==0
print(len(rows),'raw records all values, collapse and errors, min rows; independent Python libm/cmath and mpmath90-digit complex exact; equal evaluations',equal,'of',3*len(rows),'max cs discrepancy',max_complex,'max bound fraction',max_normal)
