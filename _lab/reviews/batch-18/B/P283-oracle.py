import json,gzip,hashlib
from pathlib import Path
p=Path('evidence/experiment.json')
if p.exists():rows=json.load(open(p))
else:rows=json.loads(gzip.decompress(Path('evidence/experiment.json.gz').read_bytes()))
assert len(rows)==432
better=0
for r in rows:
 w=r['width'];words=r['words'];n=len(words);last=r['lastCost']
 # independent DAG forward shortest paths with lexicographically earliest sequence of cuts
 dist=[None]*(n+1);dist[0]=(0,())
 def line(i,j):
  l=len(' '.join(words[i:j]));return ((w-l)**2 if j<n or last else 0,l)
 for j in range(1,n+1):
  candidates=[]
  for i in range(j):
   c,l=line(i,j)
   if l<=w and dist[i] is not None:candidates.append((dist[i][0]+c,dist[i][1]+(j,)))
  dist[j]=min(candidates)
 assert r['optimal']['cost']==dist[n][0] and tuple(z['j'] for z in r['optimal']['lines'])==dist[n][1]
 for method in ['greedy','optimal']:
  i=0;cost=0
  for z in r[method]['lines']:
   j=z['j'];c,l=line(i,j);assert z['i']==i and z['words']==words[i:j] and z['length']==l<=w and z['cost']==c
   if method=='greedy' and j<n:assert line(i,j+1)[1]>w
   i=j;cost+=c
  assert i==n and r[method]['cost']==cost
 better+=r['optimal']['cost']<r['greedy']['cost']
print('PASS 432 cases independent forward DAG optimum, lex tie, greedy maximal line and all raw line costs; strict improvement',better)
