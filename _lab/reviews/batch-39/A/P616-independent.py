from common import *
import math,itertools
from fractions import Fraction as F
def farey(n):
 return [[p,q] for p,q in sorted(((p,q) for q in range(1,n+1) for p in range(q+1) if math.gcd(p,q)==1),key=lambda x:F(*x))]
def ref(a,b):
 p,q=a;r,s=b;xa,xb=F(p,q),F(r,s);ra,rb=F(1,2*q*q),F(1,2*s*s)
 d2=(xa-xb)**2+(ra-rb)**2;rs=ra+rb;det=abs(p*s-r*q)
 t=d2==rs*rs;assert t==(det==1)
 touch=[(xa*rb+xb*ra)/rs,2*ra*rb/rs] if t else None
 return det,t,float(rs),math.sqrt(d2),list(map(float,touch)) if touch else None,[p+r,q+s]
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='cd8291e95c889b9900d2d0d1cef72967f31eebfbc98bd223d1e25aa0a88e92fd'
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify(Array.from({length:30},(_,i)=>M.farey(i+1))))')
 for n,a in enumerate(got,1):assert a==farey(n)
 rng=random.Random(616);cases=[]
 for n in range(1,31):
  a=farey(n)
  cases += [(x,y) for x,y in zip(a,a[1:])]
  for _ in range(15):cases.append(tuple(rng.sample(a,2)))
 ans=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([a,b])=>M.pair(a,b))))')
 for (a,b),r in zip(cases,ans):
  e=ref(a,b)
  assert (r['det'],r['tangent'],r['mediant'])==(e[0],e[1],e[5])
  assert abs(r['rsum']-e[2])<1e-12 and abs(r['distance']-e[3])<1e-12
  assert (r['touch'] is None)==(e[4] is None)
  if e[4]:assert max(abs(x-y) for x,y in zip(r['touch'],e[4]))<1e-12
 print('PASS all 30 Farey orders',sum(map(len,got)),'fractions;',len(cases),'exact rational pair distance/tangency/touch/mediants')
