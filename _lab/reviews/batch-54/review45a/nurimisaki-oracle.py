import numpy as np
from functools import lru_cache
@lru_cache(None)
def catalog(w,h):
 n=w*h;M=np.arange(1,1<<n,dtype=np.uint32)
 for y in range(h-1):
  for x in range(w-1):
   i=y*w+x;mask=(1<<i)|(1<<(i+1))|(1<<(i+w))|(1<<(i+w+1));v=M&mask;M=M[(v!=0)&(v!=mask)]
 adj=[tuple(j for j in range(n) if abs(j//w-i//w)+abs(j%w-i%w)==1) for i in range(n)]
 for i,ns in enumerate(adj):
  M=M[((M>>i&1)==0)|np.any(np.stack([(M>>j&1)>0 for j in ns]),axis=0)]
 records={}
 for m0 in M:
  m=int(m0);white={i for i in range(n) if m>>i&1};todo=[min(white)];vis=set(todo)
  while todo:
   for j in (set(adj[todo.pop()])&white)-vis:vis.add(j);todo.append(j)
  if vis!=white:continue
  deg={i:set(adj[i])&white for i in white};ends={}
  for i,ns in deg.items():
   if len(ns)!=1:continue
   j=next(iter(ns));r,c=divmod(i,w);R,C=divmod(j,w);dr,dc=R-r,C-c;count=1
   while 0<=r+dr<h and 0<=c+dc<w and ((r+dr)*w+c+dc) in white:
    r+=dr;c+=dc;count+=1
   ends[i]=count
  records.setdefault(frozenset(ends),[]).append((ends,tuple(0 if i in white else 1 for i in range(n))))
 return records
def solve(l):
 clues={int(i):int(v) for i,v in l['clues'].items()}
 return [v for e,v in catalog(l['w'],l['h']).get(frozenset(clues),[]) if all(not c or c==e[i] for i,c in clues.items())]
