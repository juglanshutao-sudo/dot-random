import itertools,collections,json,random
N=5
rects=[]
for x in range(N-1):
 for y in range(N-1):
  for w in range(2,N-x+1):
   for h in range(2,N-y+1):
    r={(i,j)for i in range(x,x+w)for j in range(y,y+h)}
    near={(i+dx,j+dy)for i,j in r for dx in [-1,0,1]for dy in [-1,0,1]}
    rects.append((r,near))
out=collections.defaultdict(list)
def enum(k,cells,kcount):
 if cells:
  r=[sum((x,y)in cells for x in range(N))for y in range(N)];c=[sum((x,y)in cells for y in range(N))for x in range(N)]
  out[tuple(r+c)].append((cells,kcount))
 for j in range(k,len(rects)):
  r,near=rects[j]
  if not cells&near:enum(j+1,cells|r,kcount+1)
enum(0,set(),0)
R=random.Random(565);cand=[(k,v[0][0],v[0][1])for k,v in out.items() if len(v)==1 and v[0][1]>=2];R.shuffle(cand);levels=[]
for k,s,n in cand:
 if len(levels)==4:break
 if len(set(k[:5]))<2 or len(set(k[5:]))<2:continue
 # Require distinct row/column signature not just reflection or rotation of selected.
 a=tuple(int((x,y)in s)for y in range(5)for x in range(5))
 def variants(a):
  for swap in [0,1]:
   for fx in [0,1]:
    for fy in [0,1]:
     yield tuple(a[(4-y if fy else y)*5+(4-x if fx else x)] if not swap else a[(4-x if fx else x)*5+(4-y if fy else y)]for y in range(5)for x in range(5))
 if any(a in list(variants(l['solution']))for l in levels):continue
 levels.append(dict(rows=list(k[:5]),cols=list(k[5:]),solution=list(a)))
assert len(levels)==4
print(json.dumps(levels))
