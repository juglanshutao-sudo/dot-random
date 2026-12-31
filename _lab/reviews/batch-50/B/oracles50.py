import itertools,collections,heapq,functools,math
def steiner_enum(n,edges,terminals):
 """Enumerate vertex subsets containing terminals and evaluate their induced MST cost."""
 T=set(terminals);others=set(range(n))-T;best=math.inf
 for k in range(len(others)+1):
  for extra in itertools.combinations(sorted(others),k):
   keep=T|set(extra)
   if not keep:return 0
   par={v:v for v in keep}
   def find(u):
    while par[u]!=u:u=par[u]
    return u
   cost=used=0
   for u,v,w in sorted(edges,key=lambda x:x[2]):
    if u not in keep or v not in keep:continue
    a,b=find(u),find(v)
    if a!=b:par[a]=b;used+=1;cost+=w
   if used==len(keep)-1:best=min(best,cost)
 return None if best==math.inf else best
def bracket_insertions(s):
 """Max noncrossing compatible original pairs gives n−2P insertion lower bound and achievable witness."""
 match={'(':')','[':']','{':'}'}
 @functools.lru_cache(None)
 def pairs(i,j):
  if i>=j:return 0
  best=pairs(i+1,j)
  for k in range(i+1,j+1):
   if match.get(s[i])==s[k]:best=max(best,1+pairs(i+1,k-1)+pairs(k+1,j))
  return best
 return len(s)-2*pairs(0,len(s)-1)
def balanced(s):
 match={'(':')','[':']','{':'}'};stack=[]
 for c in s:
  if c in match:stack.append(c)
  elif not stack or match[stack.pop()]!=c:return False
 return not stack
def is_subseq(a,b):
 i=0
 for c in b:
  if i<len(a) and a[i]==c:i+=1
 return i==len(a)
def replacement_selection(arr,m):
 """Use independent two heaps, each eligible current and frozen next."""
 i=min(m,len(arr));heap=list(arr[:i]);heapq.heapify(heap);nextheap=[];runs=[];out=[]
 while heap:
  x=heapq.heappop(heap);out.append(x)
  if i<len(arr):
   y=arr[i];i+=1;heapq.heappush(heap if y>=x else nextheap,y)
  if not heap:
   runs.append(out);out=[];heap,nextheap=nextheap,[]
 return runs
