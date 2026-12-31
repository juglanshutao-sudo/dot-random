import random,json
N=4
neighbors=[{j for j in range(16) if abs(i//N-j//N)+abs(i%N-j%N)==1} for i in range(16)]
def valid(s):
 if len(s)<2:return None
 d=[len(neighbors[i]&s) if i in s else 0 for i in range(16)]
 if any(d[i]==0 or any(d[j]==d[i] for j in neighbors[i]&s) for i in s):return None
 seen={min(s)}
 while True:
  more=seen|set.union(*(neighbors[i] for i in seen))&s
  if more==seen:break
  seen=more
 return d if seen==s else None
pool=[]
for m in range(65536):
 d=valid({i for i in range(16) if m>>i&1})
 if d:pool.append(d)
rng=random.Random(741);levels=[]
for _ in range(10000):
 sol=rng.choice([x for x in pool if sum(v>0 for v in x)>=6 and sum(v>0 for v in x)<=12])
 if any(sol==l['solution'] for l in levels):continue
 choices=[(i,v) for i,v in enumerate(sol) if v];rem=pool[:];cl=[]
 while len(rem)>1:
  cand=[(sum(x[i]==v for x in rem),(i,v)) for i,v in choices if (i,v) not in cl]
  if not cand:break
  best=min(n for n,cv in cand)
  if best==len(rem):break
  i,v=rng.choice([cv for n,cv in cand if n==best]);cl.append((i,v));rem=[x for x in rem if x[i]==v]
 if len(rem)==1 and len(cl)>=2 and len(cl)<len(choices):
  levels.append(dict(clues=cl,solution=sol))
  if len(levels)==4:break
assert len(levels)==4
json.dump(levels,open('levels.json','w'),separators=(',',':'));print(len(pool),'valid degree grids; four unique levels')
