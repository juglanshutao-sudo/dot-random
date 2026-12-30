import sys,json,itertools
from pathlib import Path
p=Path(sys.argv[1]);levels=json.load(open(p/'levels.json'))
for l in levels:
 rooms=l['rooms'];clues=l['clues'];sol=l['sol'];xs=[]
 adj={i:[j for j in range(16) if abs(i//4-j//4)+abs(i%4-j%4)==1] for i in range(16)}
 lines=[list(range(4*i,4*i+4)) for i in range(4)]+[list(range(i,16,4)) for i in range(4)]
 for b in itertools.product((0,1),repeat=16):
  if any(sum(b[i] for i in range(16) if rooms[i]==k)!=c for k,c in enumerate(clues)):continue
  if any(b[i] and any(b[j] for j in adj[i]) for i in range(16)):continue
  whites={i for i in range(16) if b[i]==0}
  if not whites:continue
  reachable={min(whites)}
  while (n:=reachable|{j for i in reachable for j in adj[i] if j in whites})!=reachable:reachable=n
  if reachable!=whites:continue
  if any(sum(rooms[i]!=rooms[j] for i,j in zip(segment,segment[1:]))>=2 for line in lines for k,grp in itertools.groupby(line,key=lambda i:b[i]) if not k for segment in [list(grp)]):continue
  xs.append(list(b))
 assert xs==[sol]
print('PASS',len(levels),'unique solution(s), exhaustive',len(levels)*65536,'assignments room count adjacency connected white boundary runs')
