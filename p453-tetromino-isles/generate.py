import random,itertools,json,collections
rng=random.Random(453);n=5;N=n*n
adj=[[j for j in range(N) if abs(i//n-j//n)+abs(i%n-j%n)==1] for i in range(N)]
def canon(cells):
 pts=[(i//n,i%n) for i in cells];forms=[]
 for swap in range(2):
  for a,b in itertools.product([-1,1],repeat=2):
   p=[(a*(y if swap else x),b*(x if swap else y)) for x,y in pts];u=min(x for x,y in p);v=min(y for x,y in p);forms.append(tuple(sorted((x-u,y-v) for x,y in p)))
 return min(forms)
known={canon(s):k for s,k in [([0,1,2,3],'I'),([0,1,2,6],'T'),([0,5,10,11],'L'),([0,1,6,7],'S')]}
blocks=[{i,i+1,i+n,i+n+1} for i in range(N) if i//n<n-1 and i%n<n-1]
def check(sets,kinds,regions):
 b=set().union(*sets)
 if any(q<=b for q in blocks):return False
 for i,s in enumerate(sets):
  for j,t in enumerate(sets[:i]):
   if kinds[j]==kinds[i] and any(v in t for u in s for v in adj[u]):return False
 seen={next(iter(b))}
 q=list(seen)
 for u in q:
  for v in adj[u]:
   if v in b and v not in seen:seen.add(v);q.append(v)
 return len(seen)==16
out=[]
for attempt in range(1500):
 seeds=rng.sample(range(N),4);regions=[{s} for s in seeds];remain=set(range(N))-set(seeds)
 while remain:
  opts=[(len(r),i,sorted({v for u in r for v in adj[u] if v in remain})) for i,r in enumerate(regions)]
  opts=[o for o in opts if o[2]]
  if not opts:break
  minsize=min(o[0] for o in opts);_,i,vs=rng.choice([o for o in opts if o[0]==minsize]);v=rng.choice(vs);regions[i].add(v);remain.remove(v)
 if remain or min(map(len,regions))<4:continue
 choices=[[(set(c),known[canon(c)]) for c in itertools.combinations(sorted(r),4) if canon(c) in known] for r in regions]
 if any(not x for x in choices):continue
 answers=[]
 for combo in itertools.product(*choices):
  sets,kinds=zip(*combo)
  if check(sets,kinds,regions):
   answers.append(set().union(*sets))
   if len(answers)>1:break
 if len(answers)==1:
  regs=[next(i for i,r in enumerate(regions) if j in r) for j in range(N)]
  if any(p['regions']==regs for p in out):continue
  print('attempt',attempt,'region sizes',list(map(len,regions)),'candidate product',__import__('math').prod(map(len,choices)),'unique')
  out.append(dict(n=n,regions=regs,solution=[int(i in answers[0]) for i in range(N)]))
  if len(out)==4:break
assert len(out)==4
open('puzzles.json','w').write(json.dumps(out,indent=2)+'\n')
