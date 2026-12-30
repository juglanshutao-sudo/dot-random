import random,json,collections,itertools
rng=random.Random(485);n=3
edges=[(4*y+x,4*y+x+1) for y in range(4) for x in range(3)]+[(4*y+x,4*(y+1)+x) for y in range(3) for x in range(4)]
cells=[[y*3+x,(y+1)*3+x,12+y*4+x,12+y*4+x+1]for y in range(3)for x in range(3)]
loops=[]
for mask in range(1,1<<9):
 e=set()
 for i in range(9):
  if mask>>i&1:e.symmetric_difference_update(cells[i])
 deg=collections.Counter(v for i in e for v in edges[i])
 if not e or any(v!=2 for v in deg.values()):continue
 seen={next(iter(deg))};q=list(seen)
 for u in q:
  for i in e:
   a,b=edges[i];v=b if u==a else a if u==b else None
   if v is not None and v not in seen:seen.add(v);q.append(v)
 if len(seen)!=len(deg):continue
 b=[int(i in e) for i in range(24)];nums=[sum(b[i] for i in c) for c in cells];loops.append((b,nums))
out=[]
for tries in range(200):
 c=tuple(sorted(rng.sample(range(9),6)))
 bucket={}
 for b,nums in loops:
  sig=tuple(nums[i] for i in c)
  if max(sig)>3:continue
  bucket.setdefault(sig,[]).append(b)
 candidates=[(sig,b[0]) for sig,b in bucket.items() if len(b)==1 and sum(b[0])>=8 and not any(p['solution']==b[0] for p in out)]
 if not candidates:continue
 sig,b=rng.choice(candidates);out.append(dict(clues=dict(zip(c,sig)),solution=b));print('clues',c,sig,'unique among',len(loops),'cell-boundary loops')
 if len(out)==4:break
assert len(out)==4
open('puzzles.json','w').write(json.dumps(out,indent=2)+'\n')
