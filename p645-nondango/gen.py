import random,itertools,json
R=random.Random(645)
def near(i):return [j for j in range(16)if abs(i%4-j%4)+abs(i//4-j//4)==1]
def triples(c):
 out=[]
 for i in c:
  x,y=i%4,i//4
  for dx,dy in [(1,0),(0,1),(1,1),(-1,1)]:
   z,w=x+2*dx,y+2*dy
   if 0<=z<4 and 0<=w<4 and (x+dx)+(y+dy)*4 in c and z+w*4 in c:out.append([i,x+dx+(y+dy)*4,z+w*4])
 return out
def solve(g,c):
 tr=triples(c);rooms=[[i for i in c if g[i]==r]for r in range(max(g)+1)]
 if any(not a for a in rooms):return []
 out=[]
 for s in itertools.product(*rooms):
  b=set(s)
  if all(0<len(b&set(t))<3 for t in tr):out.append(sorted(b))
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
 if r<3 or r>6:continue
 c=set(R.sample(range(16),R.choice([12,13,14,15])))
 if sum(sum(i in c for i,v in enumerate(g)if v==k)>1 for k in range(r))<3:continue
 s=solve(g,c)
 if len(s)==1:levels.append(dict(g=g,c=sorted(c),black=s[0]))
 if len(levels)==4:break
assert len(levels)==4
print(json.dumps(levels))
