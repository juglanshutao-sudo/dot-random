from itertools import combinations
def exact_cover(cells):
 cells=set(map(tuple,cells))
 def adj(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
 def type(t):
  y=min(x[0] for x in t);x=min(a[1] for a in t)
  return tuple(sorted((a-y,b-x) for a,b in t))
 trip=[]
 for t in combinations(cells,3):
  if sum(adj(a,b) for a,b in combinations(t,2))==2:
   trip.append((frozenset(t),type(t)))
 by={c:[(t,k) for t,k in trip if c in t] for c in cells}
 sol=[]
 def walk(rem,pieces):
  if not rem:sol.append(tuple(t for t,k in pieces));return
  def opts(c):
   return [(t,k) for t,k in by[c] if t<=rem and not any(k==l and any(adj(a,b) for a in t for b in q) for q,l in pieces)]
  chosen=min(rem,key=lambda c:len(opts(c)))
  for t,k in opts(chosen):walk(rem-t,pieces+[(t,k)])
 walk(cells,[])
 return sol
