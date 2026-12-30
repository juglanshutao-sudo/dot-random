import random,itertools,json
R=random.Random(53533);W=4;H=4
def solve(g):
 rooms=sorted(set(g)-{-1});opts=[list(itertools.permutations([i for i,v in enumerate(g) if v==r],2)) for r in rooms];out=[]
 for pairs in itertools.product(*opts):
  B={a for a,b in pairs};I={b for a,b in pairs}
  if all(i<W or g[i-W]==-1 or i-W in B for i in B) and all(i>=W*(H-1) or g[i+W]==-1 or i+W in I for i in I):
   out.append([1 if i in B else 2 if i in I else 0 for i in range(W*H)])
   if len(out)>1:break
 return out
def neighbors(i):return [j for j in range(W*H) if abs(i%W-j%W)+abs(i//W-j//W)==1]
levels=[]
for _ in range(50000):
 blocks=set(R.sample(range(16),R.choice([0,1,2,3])));g=[-1 if i in blocks else -2 for i in range(16)];r=0
 while -2 in g:
  a=R.choice([i for i,v in enumerate(g) if v==-2]);g[a]=r;room=[a]
  for k in range(R.choice([2,3,4])):
   cand=list({j for i in room for j in neighbors(i) if g[j]==-2})
   if not cand:break
   a=R.choice(cand);g[a]=r;room.append(a)
  r+=1
 if min(g.count(i) for i in range(r))<2 or r<3:continue
 ans=solve(g)
 if len(ans)==1 and g not in [l['g'] for l in levels]:levels.append(dict(g=g,solution=ans[0]))
 if len(levels)==4:break
assert len(levels)==4
print(json.dumps(levels))
