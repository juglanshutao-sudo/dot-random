import itertools,collections,math
def minimax_bottleneck(n,edges,s,directed=False):
 """Independent ascending weight threshold reachability per vertex."""
 ans=[None]*n;ans[s]=0
 for w in sorted(set(x[2] for x in edges)):
  adj=collections.defaultdict(list)
  for a,b,c in edges:
   if c<=w:
    adj[a].append(b)
    if not directed:adj[b].append(a)
  seen={s};stack=[s]
  while stack:
   u=stack.pop()
   for v in adj[u]:
    if v not in seen:seen.add(v);stack.append(v)
  for v in seen:
   if ans[v] is None:ans[v]=w
 return ans
def palindromes(s):
 c=collections.Counter(s[i:j] for i in range(len(s)) for j in range(i+1,len(s)+1) if s[i:j]==s[i:j][::-1])
 return c
def downward_paths(a,p,target):
 """Each endpoint trace ancestor chain; no prefix-frequency trick."""
 ans=[]
 for end in range(len(a)):
  v=end;total=0
  while True:
   total+=a[v]
   if total==target:ans.append((v,end))
   if v==0:break
   v=p[v-1]
 return ans
def otsu(arr):
 a=list(arr);best=-1;bestt=0
 for t in range(256):
  A=[x for x in a if x<=t];B=[x for x in a if x>t]
  if not A or not B:continue
  v=len(A)*len(B)*(sum(A)/len(A)-sum(B)/len(B))**2
  if v>best:best=v;bestt=t
 return bestt
