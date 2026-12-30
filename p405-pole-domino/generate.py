from itertools import product
from collections import defaultdict
import json
layouts=[[(4*r+c,4*r+c+1) for r in range(4) for c in (0,2)],[(4*r+c,4*(r+1)+c) for r in (0,2) for c in range(4)],[(0,1),(2,6),(3,7),(4,5),(8,12),(9,13),(10,11),(14,15)],[(0,4),(1,2),(3,7),(5,6),(8,9),(10,14),(11,15),(12,13)]]
levels=[]
for pairs in layouts:
 groups=defaultdict(list)
 for v in product((-1,0,1),repeat=8):
  b=[0]*16
  for (i,j),a in zip(pairs,v):b[i]=a;b[j]=-a
  if any(b[i] and b[i]==b[j] for i in range(16) for j in (i+1,i+4) if j<16 and (j-i==4 or i//4==j//4)):continue
  lines=[b[r*4:r*4+4] for r in range(4)]+[b[c::4] for c in range(4)]
  key=tuple((l.count(1),l.count(-1)) for l in lines)
  groups[key].append(v)
 k,v=max(((k,v[0]) for k,v in groups.items() if len(v)==1),key=lambda kv:(sum(a!=0 for a in kv[1])==5,len(set(kv[0])),kv[1]))
 levels.append(dict(pairs=pairs,clues=k,sol=v))
 print(len(groups), 'unique',sum(len(v)==1 for v in groups.values()),k,v)
open('levels.json','w').write(json.dumps(levels))
