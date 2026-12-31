import random,itertools,json
R=random.Random(613)
def near(i):return [j for j in range(16)if abs(i%4-j%4)+abs(i//4-j//4)==1]
def ray(i,d):
 dx,dy=[(0,-1),(1,0),(0,1),(-1,0)][d];x,y=i%4+dx,i//4+dy;a=[]
 while 0<=x<4 and 0<=y<4:a.append(y*4+x);x+=dx;y+=dy
 return a
cycles=[]
for root in range(16):
 def dfs(p):
  for j in near(p[-1]):
   if j==root and len(p)>=4 and p[1]<p[-1]:cycles.append(tuple(p))
   elif j>root and j not in p:dfs(p+[j])
 dfs([root])
def solve(c):
 clues={i for i,d,n in c};out=[]
 for cy in cycles:
  if clues&set(cy):continue
  b=set(range(16))-set(cy)-clues
  if any(j in b for i in b for j in near(i)):continue
  if all(sum(j in b for j in ray(i,d))==n for i,d,n in c):out.append((b,cy))
  if len(out)>1:break
 return out
levels=[]
for _ in range(10000):
 cy=R.choice(cycles);rest=sorted(set(range(16))-set(cy))
 if len(rest)<3 or len(cy)<8:continue
 b=set(R.sample(rest,R.randint(1,min(4,len(rest)-2))))
 if any(j in b for i in b for j in near(i)):continue
 pos=set(rest)-b
 if len(pos)>5:continue
 c=[]
 for i in sorted(pos):
  ds=[d for d in range(4)if ray(i,d)]
  d=R.choice(ds);c.append([i,d,sum(j in b for j in ray(i,d))])
 if not any(n>0 for i,d,n in c)or not all(any(j in ray(i,d)for i,d,n in c)for j in b):continue
 ans=solve(c)
 if len(ans)==1 and c not in [x['clues']for x in levels]:
  edges=sorted([sorted([x,y])for x,y in zip(cy,cy[1:]+cy[:1])]);levels.append(dict(clues=c,black=sorted(b),edges=edges))
 if len(levels)==4:break
assert len(levels)==4
print(json.dumps(levels))
