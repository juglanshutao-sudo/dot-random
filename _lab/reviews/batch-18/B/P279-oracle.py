import json,csv,gzip,hashlib
from pathlib import Path
from fractions import Fraction as F
# independent exact branch factorization:
# F(x,y) = E*(x-x_s)*(y-y_s)+F_s; branches classified by x-x_s.
def check(v,r):
 a,b,c,d=map(F,v);E=a-b+c-d
 x0=(a-d)/E;y0=(a-b)/E
 fs=a+(b-a)*x0+(d-a)*y0+E*x0*y0
 assert all(abs(float(z)-w)<1e-13 for z,w in zip([x0,y0],r['saddle']))
 assert abs(float(fs)-r['saddleValue'])<1e-13
 pts=[(a/(a-b),F(0)),(F(1),b/(b-c)),(d/(d-c),F(1)),(F(0),a/(a-d))]
 for (x,y),raw in zip(pts,r['cross']):
  assert a+(b-a)*x+(d-a)*y+E*x*y==0
  assert all(abs(float(z)-w)<1e-14 for z,w in zip([x,y],raw))
 if fs==0:truth='cross'
 else:
  # top and right on same x side => same connected hyperbola component
  truth='A' if (pts[0][0]>x0)==(pts[1][0]>x0) else 'B'
  if truth=='A':assert (pts[2][0]>x0)==(pts[3][0]>x0)
  else:assert (pts[0][0]>x0)==(pts[3][0]>x0) and (pts[1][0]>x0)==(pts[2][0]>x0)
 assert r['truth']==truth and r['decider']==truth and r['Q']==a*c-b*d
 return truth
rows=json.load(open('evidence/raw.json'));cs=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==len(cs)==156
# replay exact input seed generation
counts={}
for seed in [17,83,109]:
 s=seed
 def rand():
  global s
  s=(1664525*s+1013904223)%2**32;return 1+(s>>16)%50
 rr=[r for r in rows if r['seed']==seed]
 for r in rr:
  i=r['i']
  if i<50:
   sign=1 if i%2 else -1;v=[sign*rand(),-sign*rand(),sign*rand(),-sign*rand()]
  else:v=[2,-3,6,-4] if i==50 else [-2,3,-6,4]
  assert v==r['v'];z=check(v,r);counts[z]=counts.get(z,0)+1
for r,c in zip(rows,cs):
 assert int(c['seed'])==r['seed'] and int(c['i'])==r['i'] and [int(c[k]) for k in ['a','b','c','d']]==r['v']
 assert int(c['Q'])==r['Q'] and c['truth']==r['truth'] and c['decider']==r['decider']
print('PASS 156 exact bilinear saddles, Fraction factorized hyperbola branches and intersections independent',counts)
