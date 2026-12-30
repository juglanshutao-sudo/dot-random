from itertools import permutations,combinations
import json
rows=json.load(open('evidence/raw.json'))
def cross(edges,o):
 # grouped left-node pairs: count reversed positions
 s=0
 for a,b in combinations(range(6),2):
  x=[o.index(j) for i,j in edges if i==a]
  y=[o.index(j) for i,j in edges if i==b]
  s+=sum(i>j for i in x for j in y)
 return s
for r in rows:
 for k in ['initial','bary','median','optimal']: assert cross(r['edges'],r[k]['order'])==r[k]['count']
 assert min(cross(r['edges'],list(p)) for p in permutations(range(6)))==r['optimal']['count']
print(len(rows),'graphs independently enumerated',len(rows)*720,'permutations')
