from pathlib import Path
from fractions import Fraction as F
import json
R=json.loads(Path('evidence/raw.json').read_text());assert len(R)==228
accepted=0
for r in R:
 x,y,u,v=r['line'];dx=u-x;dy=v-y
 # independent slab intersection using rational min/max
 lo=F(0);hi=F(1);reject=False
 for z,d,M in [(x,dx,10),(y,dy,8)]:
  if d==0:
   if not 0<=z<=M:reject=True
   continue
  ends=sorted([F(-z,d),F(M-z,d)]);lo=max(lo,ends[0]);hi=min(hi,ends[1])
 expected=None if reject or hi<lo else [lo,hi]
 for a in [r['truth'],r['cs']['interval'],r['lb']['interval']]:
  assert (None if a is None else [F(*v) for v in a])==expected
 accepted+=expected is not None
 assert r['cs']['codes']==r['cs']['intersections']+2 and r['cs']['rounds']==r['cs']['intersections']+1
 assert 1<=r['lb']['constraints']<=4 and 0<=r['lb']['ratios']<=r['lb']['constraints']
print('PASS all 228 exact rational slab intersection intervals for CS/LB, accepted',accepted,'rejected',228-accepted,'counter invariants')
