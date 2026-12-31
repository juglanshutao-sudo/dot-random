import random,json
n=4; rng=random.Random(693);cells=set(range(16))
def adj(i):return {j for j in cells if sum(abs(a-b) for a,b in zip(divmod(i,n),divmod(j,n)))==1}
def valid(b):
 if any(adj(i)&b for i in b):return False
 w=cells-b;q={min(w)}
 while True:
  t=q|set.union(*(adj(i)&w for i in q))
  if t==q:return q==w
  q=t
def ray(i,d):
 x,y=divmod(i,n)
 return {j for j in cells if (x==j//n and abs(y-j%n)==d) or (y==j%n and abs(x-j//n)==d)}
states=[{i for i in cells if m>>i&1} for m in range(65536)]
states=[b for b in states if valid(b)]
print(len(states),'base valid states')
levels=[]
for trial in range(2000):
 b=rng.choice(states)
 if len(b)<4:continue
 clues=[[i,d] for i in cells-b for d in range(1,4) if len(ray(i,d)&b)==1];rng.shuffle(clues)
 unique=[];cand=states
 for i,d in clues:
  if any(j==i for j,_ in unique):continue
  cc=[s for s in cand if i not in s and len(ray(i,d)&s)==1]
  if len(cc)==len(cand):continue
  cand=cc;unique.append([i,d])
  if len(cand)==1:break
 if len(cand)==1 and 4<=len(unique)<=8 and sorted(b) not in [q['solution'] for q in levels]:
  levels.append(dict(clues=unique,solution=sorted(b)));print(levels[-1])
 if len(levels)==4:break
assert len(levels)==4
open('levels.json','w').write(json.dumps(levels))
