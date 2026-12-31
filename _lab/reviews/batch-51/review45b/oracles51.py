import itertools,collections,math
def feedback_min(n,edges,directed=False):
 def acyclic(removed):
  if directed:
   indeg=[0]*n;adj=[[] for _ in range(n)]
   for u,v in edges:
    if u in removed or v in removed:continue
    adj[u].append(v);indeg[v]+=1
   q=[v for v in range(n) if v not in removed and indeg[v]==0];count=0
   while q:
    u=q.pop();count+=1
    for v in adj[u]:
     indeg[v]-=1
     if indeg[v]==0:q.append(v)
   return count==n-len(removed)
  parent=list(range(n))
  def find(u):
   while parent[u]!=u:u=parent[u]
   return u
  for u,v in edges:
   if u in removed or v in removed:continue
   a,b=find(u),find(v)
   if a==b:return False
   parent[a]=b
  return True
 for k in range(n+1):
  for rem in itertools.combinations(range(n),k):
   if acyclic(set(rem)):return k,rem
def alternating(a):
 up=[1]*len(a);dn=[1]*len(a)
 for i,v in enumerate(a):
  for j in range(i):
   if v>a[j]:up[i]=max(up[i],dn[j]+1)
   if v<a[j]:dn[i]=max(dn[i],up[j]+1)
 return max(up+dn,default=0)
def tree_moments(n,edges):
 adj=collections.defaultdict(list)
 for u,v,w in edges:adj[u].append((v,w));adj[v].append((u,w))
 ans=[]
 for r in range(n):
  q=[(r,-1,0)];d=[]
  while q:
   u,prev,x=q.pop();d.append(x)
   q.extend((v,u,x+w) for v,w in adj[u] if v!=prev)
  ans.append((sum(d),sum(x*x for x in d)))
 return ans
