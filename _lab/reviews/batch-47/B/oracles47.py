import math,collections,itertools
def exact_walk(n,e,k,s):
 """Independent memoized recursive endpoint walk enumeration."""
 cache={}
 def r(v,t):
  if (v,t) in cache:return cache[v,t]
  if t==0:return 0 if v==s else math.inf
  cache[v,t]=min([r(a,t-1)+w for a,b,w in e if b==v],default=math.inf);return cache[v,t]
 return [r(v,k) for v in range(n)]
def two_intervals(a,l):
 n=len(a);best=-math.inf;witness=[]
 for i,j,k,m in itertools.combinations(range(n+1),4):
  if j-i>=l and m-k>=l:
   v=sum(a[i:j])+sum(a[k:m]);best=max(best,v)
 # allow adjacent intervals, where j==k
 for i,j,m in itertools.combinations(range(n+1),3):
  if j-i>=l and m-j>=l:best=max(best,sum(a[i:j])+sum(a[j:m]))
 return best
def subtree_freq(par,colors):
 ch=collections.defaultdict(list)
 for i,p in enumerate(par,1):ch[p].append(i)
 def descend(v):
  nodes=[v];todo=[v]
  while todo:
   u=todo.pop();nodes+=ch[u];todo+=ch[u]
  return collections.Counter(colors[x] for x in nodes)
 return [descend(v) for v in range(len(colors))]
def hysteresis(a,low,high,N):
 strong={i for i,x in enumerate(a) if x>=high};weak={i for i,x in enumerate(a) if x>=low};keep=set(strong);q=list(strong)
 while q:
  i=q.pop();x=i%N;y=i//N
  for dy in [-1,0,1]:
   for dx in [-1,0,1]:
    xx,yy=x+dx,y+dy
    if 0<=xx<N and 0<=yy<N:
     j=yy*N+xx
     if j in weak and j not in keep:keep.add(j);q.append(j)
 return keep,strong
