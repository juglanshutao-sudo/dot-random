from pathlib import Path
from fractions import Fraction as F
import json,sys,math
data=json.loads((Path(sys.argv[1])/'evidence/experiment.json').read_text());rows=data['rows'];assert len(rows)==48
base=[ [(-13,-8),(11,-8),(14,5),(4,11),(-12,9)], [(-13,-10),(13,-10),(13,-4),(-3,-4),(-3,10),(-13,10)], [(-14,-9),(14,-9),(14,9),(7,9),(7,-2),(-7,-2),(-7,9),(-14,9)]]
tot=0;cross_tot=0
for r in rows:
 seed,kind=r['seed'],r['kind'];s=seed
 def rnd():
  global s
  s=(s*1664525+1013904223)%2**32;return s/2**32
 cx=19+2*rnd();cy=15+2*rnd();angle=(rnd()-.5)*2
 if kind==2 and seed%2==0:angle=0
 pts=[[math.floor(4*(cx+x*math.cos(angle)-y*math.sin(angle))+.5),math.floor(4*(cy+x*math.sin(angle)+y*math.cos(angle))+.5)] for x,y in base[kind]]
 assert pts==r['polygon'];edges=list(zip(pts,pts[1:]+pts[:1]));filled=checks=sort_comparisons=0
 for y in range(32):
  Y=y*4+2
  crossings=[]
  for (a,b),(c,d) in edges:
   if min(b,d)<=Y<max(b,d):crossings.append(F(a)+F(Y-b,d-b)*(c-a))
  checks+=len(crossings)
  # insertion compares once per inverted predecessor and once if a <= predecessor remains
  for j,v in enumerate(crossings):
   greater=sum(u>v for u in crossings[:j])
   sort_comparisons+=greater+(greater<j)
  crossings.sort();assert len(crossings)%2==0
  # Count via point membership in paired exact rational intervals.
  inside=[any(lo<=4*x+2<hi for lo,hi in zip(crossings[::2],crossings[1::2])) for x in range(40)]
  filled+=sum(inside)
 assert r['filledRay']==r['filledScan']==r['fillWrites']==filled and r['diff']==0
 assert r['rayVisits']==1280*len(edges) and r['scanVisits']==32*len(edges)
 assert r['scanCrossings']==checks and r['rayCrossings']==40*checks
 assert r['sortComparisons']==sort_comparisons
 tot+=filled;cross_tot+=checks
assert data['summary']['compared']==48*1280 and data['summary']['fillWrites']==tot and data['summary']['scanCrossings']==cross_tot
print('48 original polygons regenerated; 61440 centers, rational paired intervals, all fill and edge/crossing counts match, insertion comparator counts verified:',tot,cross_tot)
