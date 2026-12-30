from fractions import Fraction as F
from itertools import combinations
import json,math
from pathlib import Path
a=json.loads(Path('evidence/raw.json').read_text());maxerr=0;counts=[];cache={}
def exact(p):
 pts=[tuple(map(F,q))for q in p]
 def d2(a,b):return sum((x-y)**2 for x,y in zip(a,b))
 cs=[(q,F(0))for q in pts]
 for x,y in combinations(pts,2):
  c=tuple((u+v)/2 for u,v in zip(x,y));cs.append((c,d2(c,x)))
 for x,y,z in combinations(pts,3):
  # independent linear equations: 2(y-x)·c=|y|²-|x|² and 2(z-x)·c=...
  A,B=(2*(y[i]-x[i])for i in range(2));C,D=(2*(z[i]-x[i])for i in range(2));det=A*D-B*C
  if det:
   U=sum(v*v for v in y)-sum(v*v for v in x);V=sum(v*v for v in z)-sum(v*v for v in x);c=((U*D-B*V)/det,(A*V-U*C)/det);cs.append((c,d2(c,x)))
 return next((c,r)for c,r in sorted(cs,key=lambda z:z[1])if all(d2(c,q)<=r for q in pts))
for r in a:
 key=tuple(tuple(q)for q in r['p'])
 if key not in cache:cache[key]=exact(r['p'])
 c,r2=cache[key]
 for k in ['inc','ex']:
  v=r[k]['c'];err=max(abs(v['x']-float(c[0])),abs(v['y']-float(c[1])),abs(v['r']-math.sqrt(r2)));maxerr=max(err,maxerr);assert err<1e-8
 counts.append((r['inc']['checks'],r['ex']['checks']))
print('cases',len(a),'unique point sets',len(cache),'max center/radius error',maxerr,'distance checks totals',sum(x for x,y in counts),sum(y for x,y in counts),'incremental more/equal/less',sum(x>y for x,y in counts),sum(x==y for x,y in counts),sum(x<y for x,y in counts))
