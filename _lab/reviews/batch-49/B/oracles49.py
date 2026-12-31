import heapq,collections
def second_walk(n,e,s,t,directed=False):
 adj=collections.defaultdict(list)
 for u,v,w in e:
  adj[u].append((v,w))
  if not directed:adj[v].append((u,w))
 # independent best-first distinct lengths per endpoint.
 q=[(0,s)];seen=[[] for i in range(n)]
 while q:
  d,u=heapq.heappop(q)
  if d in seen[u] or len(seen[u])>=2:continue
  seen[u].append(d)
  if u==t and len(seen[u])==2:return seen[u]
  for v,w in adj[u]:heapq.heappush(q,(d+w,v))
 return seen[t]
def lcs(a,b):
 prev=[0]*(len(b)+1)
 for x in a:
  row=[0]
  for j,y in enumerate(b,1):row.append(prev[j-1]+1 if x==y else max(row[-1],prev[j]))
  prev=row
 return prev[-1]
def issubseq(a,b):
 j=0
 for x in b:
  if j<len(a) and a[j]==x:j+=1
 return j==len(a)
def descendants(par,n,root):
 ch=collections.defaultdict(list)
 for i,p in enumerate(par,1):ch[p].append(i)
 todo=[root];v=[]
 while todo:
  u=todo.pop();v.append(u);todo+=ch[u]
 return v
