from pathlib import Path
import json,math,sympy as sp
p=Path(__file__).parent;rows=json.loads((p/'evidence/algorithm.json').read_text());t=sp.symbols('t');oracle=[]
for r in rows:
 P=r['p'];Q=[sp.Rational(str(v)) for v in r['q']]
 B=[sp.expand((1-t)**3*P[0][j]+3*(1-t)**2*t*P[1][j]+3*(1-t)*t*t*P[2][j]+t**3*P[3][j]) for j in [0,1]]
 obj=sp.expand(sum((b-q)**2 for b,q in zip(B,Q)));poly=sp.Poly(sp.diff(obj,t),t);candidates=[sp.Rational(0),sp.Rational(1)]
 if not poly.is_zero:
  for (a,b),mult in sp.polys.polytools.intervals(poly,eps=sp.Rational(1,10**24)):
   if b>=0 and a<=1:candidates.append(min(sp.Rational(1),max(sp.Rational(0),(a+b)/2)))
 vals=[(sp.N(obj.subs(t,v),60),v) for v in candidates];best=min(vals,key=lambda z:z[0]);d=float(sp.sqrt(best[0]));item={'t':float(best[1]),'d':d,'roots':[float(v) for v in candidates[2:]],'constantDerivative':poly.is_zero}
 assert r['bounded']['d']>=d-1e-10 and r['bounded']['d']-d<=r['bounded']['gap']+1e-10
 assert r['uniform']['d']>=d-1e-10
 oracle.append(item)
rows=[dict(r,truth=o) for r,o in zip(rows,oracle)]
(p/'evidence/raw.json').write_text(json.dumps(rows,indent=2)+'\n')
(p/'truth.js').write_text('const TRUTH='+json.dumps(oracle,separators=(',',':'))+';')
print('PASS 36 exact rational-polynomial stationary root intervals and endpoint comparison')
print('Uniform error max',max(r['uniform']['d']-r['truth']['d'] for r in rows),'Bounded error max',max(r['bounded']['d']-r['truth']['d'] for r in rows))
