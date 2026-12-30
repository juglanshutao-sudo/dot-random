import json
from collections import defaultdict
layouts=[[0,0,1,2,0,0,1,2,3,4,4,4,3,5,5,5],[0,0,1,1,2,3,1,1,2,3,4,5,2,3,4,5],[0,0,0,1,2,2,2,1,3,4,4,5,3,4,4,5],[0,1,1,1,0,2,2,3,4,2,2,3,4,5,5,5]]
def valid(b,r):
 white={i for i in range(16) if not b>>i&1}
 if not white:return False
 adj=lambda i:[j for j in (i-4,i+4,i-1,i+1) if 0<=j<16 and abs(i//4-j//4)+abs(i%4-j%4)==1]
 if any(any(j not in white for j in adj(i)) for i in range(16) if i not in white):return False
 seen={next(iter(white))};todo=list(seen)
 while todo:
  for j in adj(todo.pop()):
   if j in white and j not in seen:seen.add(j);todo.append(j)
 if seen!=white:return False
 for line in [[4*i+j for j in range(4)] for i in range(4)]+[[4*j+i for j in range(4)] for i in range(4)]:
  edges=0;last=None
  for i in line:
   if i not in white:edges=0;last=None
   else:
    edges+=int(last is not None and last!=r[i]);last=r[i]
    if edges>=2:return False
 return True
levels=[]
for r in layouts:
 groups=defaultdict(list)
 for b in range(65536):
  if valid(b,r):groups[tuple(sum((b>>i)&1 for i,z in enumerate(r) if z==j) for j in range(max(r)+1))].append(b)
 opts=[(k,bs[0]) for k,bs in groups.items() if len(bs)==1]
 assert opts
 k,b=max(opts,key=lambda z:(sum(z[0]) in (4,5,6),len(set(z[0])),z[1]))
 levels.append(dict(rooms=r,clues=k,sol=[(b>>i)&1 for i in range(16)]))
 print('groups',len(groups),'unique',len(opts),'chosen',k,b)
open('levels.json','w').write(json.dumps(levels))
