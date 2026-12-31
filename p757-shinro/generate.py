import random,json,itertools
N=4
dirs=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]
def ray(i,d):
 r,c=divmod(i,N);dy,dx=dirs[d];a=[]
 while 0<=r+dy<N and 0<=c+dx<N:
  r+=dy;c+=dx;a.append(r*N+c)
 return set(a)
def totals(s):return ([sum(i//N==r for i in s) for r in range(N)],[sum(i%N==c for i in s) for c in range(N)])
rng=random.Random(757);levels=[];pool=[set(s) for s in itertools.combinations(range(16),5)]
for _ in range(1000):
 s=rng.choice(pool);rr,cc=totals(s)
 if any(sorted(s)==l['solution'] for l in levels):continue
 rem=[u for u in pool if totals(u)==(rr,cc)];cl=[]
 choices=[(i,d) for i in range(16) if i not in s for d in range(8) if ray(i,d)&s]
 initial=len(rem)
 while len(rem)>1:
  cand=[(sum(i not in u and bool(ray(i,d)&u) for u in rem),(i,d)) for i,d in choices if all(i!=j for j,_ in cl)]
  if not cand:break
  best=min(n for n,c in cand)
  if best==len(rem):break
  i,d=rng.choice([c for n,c in cand if n==best]);cl.append((i,d));rem=[u for u in rem if i not in u and ray(i,d)&u]
 if len(rem)==1 and len(cl)>=2 and any(d%2 for i,d in cl) and initial>=5:
  levels.append(dict(rows=rr,cols=cc,clues=cl,solution=sorted(s)))
  if len(levels)==4:break
assert len(levels)==4
json.dump(levels,open('levels.json','w'),separators=(',',':'));print('4 unique from all 4368 five-hole sets; independent row-column grouping / ray sets')
