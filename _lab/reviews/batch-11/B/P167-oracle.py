import itertools,json
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text())['rows'];assert len(rows)==108
def boxes(k,n,seed):
 def rng():
  nonlocal seed;seed=(seed*1664525+1013904223)%2**32;return seed>>8
 def r(m):return rng()%m
 out=[]
 for i in range(n):
  if k==2:out.append((50,50,50,50));continue
  if k==0:x,y=r(101),r(101)
  else:
   a,b=[(20,25),(50,50),(78,75)][i%3];x,y=a+r(17)-8,b+r(17)-8
  w,h=r(10),r(10);out.append((x,y,min(100,x+w),min(100,y+h)))
 return out
for row in rows:
 n,g=row['n'],row['size'];B=boxes(row['kind'],n,row['seed'])
 G=[tuple(v//g for v in b)for b in B];over=[];candidate=raw=0
 for (i,a),(j,b) in itertools.combinations(enumerate(B),2):
  # Closed intervals intersect iff intersection bounds exist in both dimensions.
  common=lambda a,b:(min(a[2],b[2])-max(a[0],b[0]),min(a[3],b[3])-max(a[1],b[1]))
  dx,dy=common(a,b)
  if dx>=0 and dy>=0:over.append(i*n+j)
  dx,dy=common(G[i],G[j])
  if dx>=0 and dy>=0:candidate+=1;raw+=(dx+1)*(dy+1)
 # Union grid keys from each rectangle's integer index bounds.
 occupied=set();ins=0
 for x1,y1,x2,y2 in G:
  ins+=(x2-x1+1)*(y2-y1+1);occupied.update(itertools.product(range(x1,x2+1),range(y1,y2+1)))
 assert row==dict(seed=row['seed'],kind=row['kind'],n=n,size=g,bruteTests=n*(n-1)//2,gridTests=candidate,candidates=candidate,rawPairs=raw,insertions=ins,cells=len(occupied),matches=len(over),missing=0,extra=0,brutePairs=over,gridPairs=over)
print(len(rows),'all raw lists + grid candidate and multiplicity counts by independent rectangle intersection, degenerate closed-contact included')
