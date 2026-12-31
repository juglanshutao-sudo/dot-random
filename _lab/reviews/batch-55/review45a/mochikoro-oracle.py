import numpy as np
from scipy.ndimage import label,find_objects
from functools import lru_cache
@lru_cache(None)
def catalog(w,h):
 n=w*h;M=np.arange(1,1<<n,dtype=np.uint32)
 for y in range(h-1):
  for x in range(w-1):
   i=y*w+x;mask=(1<<i)|(1<<(i+1))|(1<<(i+w))|(1<<(i+w+1));M=M[(M&mask)!=0]
 out=[]
 for m in M:
  A=((m>>np.arange(n))&1).reshape(h,w).astype(bool)
  if label(A,np.ones((3,3)))[1]!=1:continue
  L,k=label(A)
  counts=np.bincount(L.ravel());boxes=find_objects(L)
  if any(counts[i+1]!=np.prod([s.stop-s.start for s in box]) for i,box in enumerate(boxes)):continue
  out.append((L.ravel(),counts,tuple(np.logical_not(A).astype(int).ravel())))
 return out
def solve(l):
 c={int(i):v for i,v in l['clues'].items()};ans=[]
 for L,C,b in catalog(l['w'],l['h']):
  ids=[L[i] for i in c]
  if 0 in ids or len(set(ids))!=len(ids):continue
  if all(C[L[i]]==v for i,v in c.items()):ans.append(b)
 return ans
