import random,itertools,json
R=random.Random(597)
def nb(i):return [j for j in range(16)if abs(i%4-j%4)+abs(i//4-j//4)==1]
def solve(g,c):
 rooms=[[i for i,v in enumerate(g)if v==r]for r in range(max(g)+1)]
 opts=[]
 for room in rooms:
  opt=[]
  for row in itertools.permutations(range(1,len(room)+1)):
   d=dict(zip(room,row))
   if all((not c[i] or c[i]==d[i])and(i+4 not in d or d[i]>d[i+4])for i in room):opt.append(d)
  opts.append(opt)
 p={};out=[]
 def rec(k):
  if len(out)>1:return
  if k==len(rooms):out.append([p[i]for i in range(16)]);return
  for d in opts[k]:
   if any(j in p and p[j]==v for i,v in d.items()for j in nb(i)):continue
   p.update(d);rec(k+1)
   for i in d:del p[i]
 rec(0);return out
levels=[]
for _ in range(1000):
 g=[-1]*16;r=0
 while -1 in g:
  i=R.choice([i for i,v in enumerate(g)if v<0]);g[i]=r;room=[i]
  for k in range(R.choice([1,2,3])):
   cand=list({j for i in room for j in nb(i)if g[j]<0})
   if not cand:break
   i=R.choice(cand);g[i]=r;room.append(i)
  r+=1
 ans=solve(g,[0]*16)
 if not ans:continue
 s=ans[0];c=s[:]
 for i in R.sample(range(16),16):
  old=c[i];c[i]=0
  if len(solve(g,c))!=1:c[i]=old
 if sum(v>0 for v in c)<1 or sum(v>0 for v in c)>7:continue
 levels.append(dict(g=g,c=c,solution=s))
 if len(levels)==4:break
assert len(levels)==4
print(json.dumps(levels))
