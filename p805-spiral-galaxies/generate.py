import random,json
N=4
nbr=[{j for j in range(16) if abs(i//4-j//4)+abs(i%4-j%4)==1} for i in range(16)]
def connected(s):
 if not s:return False
 seen={min(s)}
 while True:
  n=seen|set.union(*(nbr[i] for i in seen))&s
  if n==seen:return seen==s
  seen=n
def mandatory(cx,cy):return {i for i in range(16) if 2*(i%4)<=cx<=2*(i%4)+2 and 2*(i//4)<=cy<=2*(i//4)+2}
shapes=[]
for m in range(1,65536):
 s={i for i in range(16) if m>>i&1};ys=[i//4 for i in s];xs=[i%4 for i in s];cx=min(xs)+max(xs)+1;cy=min(ys)+max(ys)+1
 if not mandatory(cx,cy)<=s:continue
 if any((cy-i//4-1)*4+cx-i%4-1 not in s for i in s):continue
 # also ensure mirrored row/column independently in bounds (box-derived centers guarantee)
 if connected(s):shapes.append(((cx,cy),s))
bycell={i:[(c,s) for c,s in shapes if i in s] for i in range(16)}
def solutions(centers):
 opts=[]
 for c in centers:
  other=set.union(set(),*(mandatory(*d) for d in centers if d!=c))
  opts.append([s for k,s in shapes if k==c and not s&other])
 ans=[]
 def go(used,path):
  if len(ans)>1:return
  if len(path)==len(opts):
   if len(used)==16:ans.append(path)
   return
  for s in opts[len(path)]:
   if not used&s:go(used|s,path+[sorted(s)])
 go(set(),[]);return ans
rng=random.Random(805);levels=[]
for trial in range(10000):
 used=set();parts=[]
 while len(used)<16:
  i=min(set(range(16))-used);cand=[(c,s) for c,s in bycell[i] if not used&s and len(s)<=9]
  if not cand:break
  c,s=rng.choice(cand);parts.append((c,s));used|=s
 if len(used)<16 or len(parts)<3 or len(parts)>7:continue
 if not any(len(s)<(max(i//4 for i in s)-min(i//4 for i in s)+1)*(max(i%4 for i in s)-min(i%4 for i in s)+1) for _,s in parts):continue
 centers=[c for c,s in parts];ans=solutions(centers)
 if len(ans)!=1 or any(sorted(centers)==sorted(map(tuple,l['centers'])) for l in levels):continue
 levels.append(dict(centers=centers,solution=ans[0]))
 if len(levels)==4:break
assert len(levels)==4
json.dump(levels,open('levels.json','w'),separators=(',',':'));print(len(shapes),'valid symmetric connected regions; four unique partitions incl nonrectangular galaxy')
