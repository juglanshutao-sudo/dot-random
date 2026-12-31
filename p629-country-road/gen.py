import random,itertools,json
R=random.Random(629)
def near(i):return [j for j in range(16)if abs(i%4-j%4)+abs(i//4-j//4)==1]
cycles=[]
for root in range(16):
 def walk(p):
  for j in near(p[-1]):
   if j==root and len(p)>=4 and p[1]<p[-1]:cycles.append(tuple(p))
   elif j>root and j not in p:walk(p+[j])
 walk([root])
def choices(g):
 out=[]
 for cy in cycles:
  if len(cy)<4:continue
  w=set(cy);r=max(g)+1;cnt=[sum(g[i]==k for i in cy)for k in range(r)];cross=[0]*r
  for i,j in zip(cy,cy[1:]+cy[:1]):
   if g[i]!=g[j]:cross[g[i]]+=1;cross[g[j]]+=1
  if cross!=[2]*r or any(i not in w and j not in w and g[i]!=g[j]for i in range(16)for j in near(i)):continue
  out.append((cy,cnt))
 return out
levels=[]
for _ in range(2000):
 g=[-1]*16;r=0
 while -1 in g:
  i=R.choice([i for i,v in enumerate(g)if v<0]);g[i]=r;room=[i]
  for k in range(R.choice([1,2,3,4])):
   cand=list({j for i in room for j in near(i)if g[j]<0})
   if not cand:break
   i=R.choice(cand);g[i]=r;room.append(i)
  r+=1
 if r<3 or r>6:continue
 a=choices(g);R.shuffle(a)
 for cy,c in a:
  if len(cy)<8 or len(cy)>14:continue
  def matching(c):return sum(all(not v or v==q[i]for i,v in enumerate(c))for _,q in a)
  if matching(c)!=1:continue
  c=c[:]
  for k in R.sample(range(r),r):
   v=c[k];c[k]=0
   if matching(c)!=1:c[k]=v
  if not any(c) or 0 not in c:continue
  e=sorted(sorted([i,j])for i,j in zip(cy,cy[1:]+cy[:1]));levels.append(dict(g=g,c=c,edges=e));break
 if len(levels)==4:break
assert len(levels)==4
print(json.dumps(levels))
