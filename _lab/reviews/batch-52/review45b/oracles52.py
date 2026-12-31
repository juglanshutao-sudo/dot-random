import math,collections,functools
def max_product(a):
 best=None
 for i in range(len(a)):
  p=1
  for j in range(i,len(a)):
   p*=a[j]
   if best is None or p>best:best=p
 return best
def lcs(a,b):
 prev=[0]*(len(b)+1)
 for x in a:
  row=[0]
  for j,y in enumerate(b,1):row.append(prev[j-1]+1 if x==y else max(row[-1],prev[j]))
  prev=row
 return prev[-1]
def min_pal_insert(s):
 return len(s)-lcs(s,s[::-1])
def sub(a,b):
 i=0
 for x in b:
  if i<len(a) and a[i]==x:i+=1
 return i==len(a)
def tree_xor(n,edges,queries):
 adj=collections.defaultdict(list)
 for i,(u,v,w) in enumerate(edges):adj[u].append((v,i));adj[v].append((u,i))
 weights=[r[2] for r in edges];ans=[]
 def path(s,t):
  stack=[(s,-1,0)]
  while stack:
   u,prev,x=stack.pop()
   if u==t:return x
   stack.extend((v,u,x^weights[i]) for v,i in adj[u] if v!=prev)
 return path,weights
