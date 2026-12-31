import math,itertools,random
def cyclic_min_mean(n,edges):
 """Enumerate vertex-simple directed cycles, only smallest start to eliminate rotations."""
 adj=[[] for _ in range(n)]
 for u,v,w in edges:adj[u].append((v,w))
 best=None
 for s in range(n):
  def walk(v,seen,weight):
   nonlocal best
   for u,w in adj[v]:
    if u==s:
     x=(weight+w)/len(seen)
     if best is None or x<best:best=x
    elif u>s and u not in seen:walk(u,seen|{u},weight+w)
  walk(s,{s},0)
 return best
def bounded_max(a,lo,hi):
 vals=[(sum(a[i:j]),i,j) for i in range(len(a)) for j in range(i+lo,min(len(a),i+hi)+1)]
 return max(x[0] for x in vals),[(i,j) for v,i,j in vals if v==max(q[0] for q in vals)]
def tree_path_counts(n,edges,queries):
 adj=[[] for _ in range(n)];c=[0]*len(edges)
 for i,(u,v) in enumerate(edges):adj[u].append((v,i));adj[v].append((u,i))
 for u,v in queries:
  q=[(u,-1,[])]
  while q:
   x,prev,path=q.pop()
   if x==v:
    for i in path:c[i]+=1
    break
   q.extend((y,x,path+[i]) for y,i in adj[x] if y!=prev)
 return c
def verify_robin(table,keys,hashfn,empty=None):
 """Independent occupancy, per-key distance and successful early-stop search proof."""
 n=len(table)
 assert sorted(x for x in table if x!=empty)==sorted(set(keys))
 for k in set(keys):
  start=hashfn(k)%n;found=False
  for d in range(n):
   pos=(start+d)%n;other=table[pos]
   assert other!=empty,(table,k,'encountered empty before existing key')
   if other==k:found=True;break
   assert (pos-hashfn(other))%n>=d,(k,other,d,'premature Robin Hood stop')
  assert found,(k,table)
 return True
