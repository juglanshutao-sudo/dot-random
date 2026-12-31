import random,json,itertools
r=random.Random(821)
def solve(n,black):
 w=set(range(n*n))-set(black)
 def adj(a,b):return abs(a%n-b%n)+abs(a//n-b//n)==1
 def typ(g):
  x=min(a%n for a in g);y=min(a//n for a in g)
  return frozenset((a%n-x,a//n-y) for a in g)
 shapes=[frozenset(g) for g in itertools.combinations(sorted(w),3) if all(any(adj(a,b) for b in g) for a in g)]
 tt={g:typ(g) for g in shapes};out=[]
 def go(rem,gs):
  if len(out)==2:return
  if not rem:out.append([sorted(g) for g in gs]);return
  opts=[g for g in shapes if g<=rem and all(tt[g]!=tt[h] or not any(adj(a,b) for a in g for b in h) for h in gs)]
  a=min(rem,key=lambda a:sum(a in g for g in opts))
  for g in opts:
   if a in g:go(rem-g,gs+[g])
 go(w,[]);return out
levels=[]
for n,nb in [(4,4),(5,7),(5,4),(6,9)]:
 for _ in range(5000):
  b=sorted(r.sample(range(n*n),nb));s=solve(n,b)
  if len(s)==1 and all(x['black']!=b or x['n']!=n for x in levels):
   levels.append(dict(n=n,black=b,solution=s[0]));break
 else:raise RuntimeError('not found')
json.dump(levels,open('levels.json','w'));print([(l['n'],l['black'],len(l['solution'])) for l in levels]);assert len(levels)==4
