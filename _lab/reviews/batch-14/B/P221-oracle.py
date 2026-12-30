import json,math,gzip
from pathlib import Path
rows=json.load(open('evidence/experiment.json') if Path('evidence/experiment.json').exists() else gzip.open('evidence/experiment.json.gz','rt'));assert len(rows)==1200
MASK=2**32-1
def gen(seed):
 s=seed
 while True:
  s=(s+0x9e3779b9)&MASK
  x=((s^(s>>16))*0x21f0aaad)&MASK
  x=((x^(x>>15))*0x735a2d97)&MASK
  yield x^(x>>15)
def rand(g,n):
 limit=2**32//n*n
 while True:
  x=next(g)
  if x<limit:return x%n
for r in rows:
 n,k,seed,ty=[r[x] for x in ('n','k','seed','type')];d=n//k
 data=[i if ty=='ramp' else (100 if not i%d else 0) if ty=='periodic' else 100 if 2*i>=n else 0 for i in range(n)]; assert data==r['data']
 target=sum(data)/n;g=gen(seed);chosen={i:i for i in range(k)}
 for i in range(k,n):
  j=rand(g,i+1)
  if j<k:chosen[j]=i
 offset=rand(gen(seed^0xfedcba98),d); assert r['offset']==offset
 methods=[list(chosen.values()),list(range(k)),list(range(0,n,d)),list(range(offset,n,d))]
 for m,ids in zip(r['methods'],methods):
  mean=sum(data[i] for i in ids)/k
  assert m['ids']==ids and m['mean']==mean and m['error']==mean-target and len(set(ids))==k
 assert r['target']==target
# independent finite distribution check enumerate exact probabilities of all k=2, n=5 selection states, no PRNG
from fractions import Fraction
from collections import defaultdict
dist={(0,1):Fraction(1)}
for i in range(2,5):
 new=defaultdict(Fraction)
 for s,p in dist.items():
  for j in range(i+1):
   z=list(s)
   if j<2:z[j]=i
   new[tuple(sorted(z))]+=p/(i+1)
 dist=new
assert len(dist)==10 and set(dist.values())=={Fraction(1,10)}
print('PASS 1200 generated streams all 4800 exact sample lists and estimation errors; exhaustive small reservoir distribution uniform')
