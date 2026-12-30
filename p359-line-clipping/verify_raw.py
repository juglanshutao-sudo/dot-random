from pathlib import Path
from fractions import Fraction
import json
p=Path(__file__).parent;rows=json.loads((p/'evidence/raw.json').read_text())
for r in rows:
 x,y,u,v=r['line'];dx=u-x;dy=v-y
 # exact intersection by independent rectangle edge segment equations
 candidates=[Fraction(0),Fraction(1)]
 for k in [0,10]:
  if dx:
   q=Fraction(k-x,dx)
   if 0<=y+dy*q<=8:candidates.append(q)
 for k in [0,8]:
  if dy:
   q=Fraction(k-y,dy)
   if 0<=x+dx*q<=10:candidates.append(q)
 inside=sorted(t for t in candidates if 0<=t<=1 and 0<=x+dx*t<=10 and 0<=y+dy*t<=8)
 result=[[inside[0].numerator,inside[0].denominator],[inside[-1].numerator,inside[-1].denominator]] if inside else None
 assert result==r['truth']==r['cs']['interval']==r['lb']['interval'],r
print('PASS independent exact Fraction oracle',len(rows),'intervals')
