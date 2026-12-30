from pathlib import Path
import sys,json,math,itertools,collections
p=Path(sys.argv[1]);data=json.loads((p/'evidence/experiment.json').read_text());rows=data['rows'];assert len(rows)==108
def points(kind,n,seed):
 def gen():
  nonlocal seed
  while True:
   seed=(seed*1664525+1013904223)%2**32;yield seed>>8
 stream=gen();r=lambda m:next(stream)%m;ret=[]
 for i in range(n):
  if kind==2:ret.append((50,50,50,50));continue
  if kind==0:x,y=r(101),r(101)
  else:
   u,v=[(20,25),(50,50),(78,75)][i%3];x,y=u+r(17)-8,v+r(17)-8
  ret.append((x,y,min(100,x+r(10)),min(100,y+r(10))))
 return ret
sums=collections.Counter();equal=0
for row in rows:
 n,kind,sz=row['n'],row['kind'],row['size'];boxes=points(kind,n,row['seed'])
 allpairs=list(itertools.combinations(range(n),2))
 true=[];candidate=[];raw=0;cells=[]
 for a,b,c,d in boxes:cells.append(set(itertools.product(range(a//sz,c//sz+1),range(b//sz,d//sz+1))))
 for i,j in allpairs:
  a,b,c,d=boxes[i];u,v,w,z=boxes[j]
  if max(a,u)<=min(c,w) and max(b,v)<=min(d,z):true.append(i*n+j)
  k=len(cells[i]&cells[j]);raw+=k
  if k:candidate.append(i*n+j)
 exp=dict(bruteTests=len(allpairs),gridTests=len(candidate),candidates=len(candidate),rawPairs=raw,insertions=sum(map(len,cells)),cells=len(set.union(*cells)),matches=len(true),missing=len(set(true)-set(candidate)),extra=0,brutePairs=true,gridPairs=[v for v in candidate if v in set(true)])
 for key,v in exp.items():assert row[key]==v,(row['seed'],kind,n,sz,key)
 sums.update({k:v for k,v in exp.items() if isinstance(v,int)})
 equal+=len(candidate)==len(allpairs)
assert len({(r['seed'],r['kind'],r['size'],r['n']) for r in rows})==108
print('108 scenarios exact pair intersection and bucket set independent verification',dict(sums),'equal tests',equal)
