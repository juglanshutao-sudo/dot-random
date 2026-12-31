import random,itertools,json
R=random.Random(661)
def near(i):return [j for j in range(16)if abs(i%4-j%4)+abs(i//4-j//4)==1]
def solve(g):
 rooms=[[i for i,v in enumerate(g)if v==r]for r in range(max(g)+1)]
 opts=[list(itertools.combinations(a,2))for a in rooms];out=[]
 for q in itertools.product(*opts):
  b=set(itertools.chain.from_iterable(q))
  if all(sum(j in b for j in near(i))==1 for i in b):out.append(sorted(b))
  if len(out)>1:break
 return out
levels=[]
for _ in range(20000):
 g=[-1]*16;r=0
 while -1 in g:
  i=R.choice([i for i,v in enumerate(g)if v<0]);g[i]=r;room=[i]
  for k in range(R.choice([1,2,3,4])):
   cand=list({j for i in room for j in near(i)if g[j]<0})
   if not cand:break
   i=R.choice(cand);g[i]=r;room.append(i)
  r+=1
 if not 3<=r<=5 or any(g.count(i)<2 for i in range(r)) or sum(g.count(i)>2 for i in range(r))<2:continue
 s=solve(g)
 if len(s)==1 and any(g[i]!=g[j]for i in s[0]for j in near(i)if j in s[0]):levels.append(dict(g=g,black=s[0]))
 if len(levels)==4:break
assert len(levels)==4
print(json.dumps(levels))
