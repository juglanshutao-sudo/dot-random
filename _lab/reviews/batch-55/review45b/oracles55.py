import itertools,collections,math
def shortest_superstring(words):
 a=sorted(set(words));a=[s for s in a if not any(s!=t and s in t for t in a)]
 if not a:return ''
 def merge(s,t):
  if t in s:return s
  p=max([0]+[k for k in range(1,min(len(s),len(t))+1) if s[-k:]==t[:k]])
  return s+t[p:]
 best=None
 for order in itertools.permutations(a):
  s=''
  for t in order:s=merge(s,t)
  if best is None or (len(s),s)<(len(best),best):best=s
 return best
def distinct_pal(s):
 ans=set()
 for k in range(1,len(s)+1):
  for z in itertools.combinations(s,k):
   if z==z[::-1]:ans.add(''.join(z))
 return len(ans)
def connected_k(n,edges,w,k):
 if k==0:return 0
 adj=[set() for _ in range(n)]
 for a,b in edges:adj[a].add(b);adj[b].add(a)
 ans=None
 for q in itertools.combinations(range(n),k):
  # induced subgraph of a tree connected iff exactly k−1 edges
  mask=set(q)
  if sum(len(adj[i]&mask)for i in q)==2*(k-1):
   v=sum(w[i] for i in q);ans=v if ans is None else max(ans,v)
 return ans
def list_search(a,queries,mode):
 a=a[:];cost=swaps=0;trace=[]
 for t in queries:
  if t not in a:cmp=len(a);n=0;pos=-1
  else:
   pos=a.index(t);cmp=pos+1;n=0
   if mode=='mtf':
    a.remove(t);a.insert(0,t);n=pos
   elif mode=='transpose' and pos>0:
    a[pos-1],a[pos]=a[pos],a[pos-1];n=1
  cost+=cmp;swaps+=n;trace.append((pos,cmp,n,a[:]))
 return cost,swaps,a,trace
