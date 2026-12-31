import random,json
N=4
nbr=[{j for j in range(16) if abs(j//4-i//4)+abs(j%4-i%4)==1} for i in range(16)]
def groups(cells):
 rem=set(cells);out=[]
 while rem:
  seen={min(rem)}
  while True:
   more=seen|set.union(*(nbr[i] for i in seen))&rem
   if more==seen:break
   seen=more
  rem-=seen;out.append(seen)
 return out
def signature(s):
 if len(groups(set(range(16))-s))!=1:return None
 blocks=groups(s)
 for g in blocks:
  rr=[i//4 for i in g];cc=[i%4 for i in g];h=max(rr)-min(rr)+1;w=max(cc)-min(cc)+1
  if h!=w or len(g)!=h*w:return None
 return [None if i in s else sum(len(g) for g in blocks if nbr[i]&g) for i in range(16)]
pool=[]
for m in range(65536):
 s={i for i in range(16) if m>>i&1};v=signature(s)
 if v is not None:pool.append((s,v))
rng=random.Random(789);levels=[]
for _ in range(1000):
 s,v=rng.choice([p for p in pool if any(len(g)>=4 for g in groups(p[0]))])
 if any(sorted(s)==l['solution'] for l in levels):continue
 rem=pool[:];choices=[(i,x) for i,x in enumerate(v) if x is not None];cl=[]
 while len(rem)>1:
  cand=[(sum(u[i]==x for _,u in rem),(i,x)) for i,x in choices if all(i!=j for j,_ in cl)]
  if not cand:break
  best=min(n for n,c in cand)
  if best==len(rem):break
  i,x=rng.choice([c for n,c in cand if n==best]);cl.append((i,x));rem=[(a,u) for a,u in rem if u[i]==x]
 if len(rem)==1 and len(cl)>=2:
  # optionally replace one positive clue with question if uniqueness holds
  for j,(i,x) in enumerate(cl):
   if x<=0:continue
   alt=cl[:];alt[j]=(i,'?')
   if sum(all((u[k] is not None and u[k]>0) if val=='?' else u[k]==val for k,val in alt) for _,u in pool)==1:cl=alt;break
  if not any(x=='?' for _,x in cl):
   extra=[i for i,x in choices if x>0 and all(i!=j for j,_ in cl)]
   if extra:cl.append((rng.choice(extra),'?'))
  levels.append(dict(clues=cl,solution=sorted(s)))
  if len(levels)==4:break
assert len(levels)==4
json.dump(levels,open('levels.json','w'),separators=(',',':'));print(len(pool),'valid square-components/white-connected masks; four unique')
