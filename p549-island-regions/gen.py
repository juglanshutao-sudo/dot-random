import random,itertools,json
R=random.Random(549);N=16
def nb(i):return [j for j in range(N) if abs(i%4-j%4)+abs(i//4-j//4)==1]
def conn(s):
 a={next(iter(s))}
 while True:
  b=a|{j for i in a for j in nb(i) if j in s}
  if a==b:return a==s
  a=b
def solve(g,c):
 rooms=[set(i for i,r in enumerate(g) if r==k) for k in range(len(c))]
 opts=[[set(t) for n in ([c[k]] if c[k] else range(1,len(r)+1)) for t in itertools.combinations(r,n) if conn(set(t))]for k,r in enumerate(rooms)]
 adj={(g[i],g[j])for i in range(16)for j in nb(i)if g[i]!=g[j]}
 out=[]
 def rec(sel):
  k=len(sel)
  if k==len(rooms):out.append([int(any(i in s for s in sel)) for i in range(16)]);return
  for s in opts[k]:
   if any((k,j) in adj and (len(s)==len(t) or any(b in t for a in s for b in nb(a)))for j,t in enumerate(sel)):continue
   rec(sel+[s])
   if len(out)>1:return
 rec([]);return out
levels=[]
for _ in range(10000):
 g=[-1]*16;r=0
 while -1 in g:
  i=R.choice([i for i in range(16)if g[i]<0]);g[i]=r;room=[i]
  for j in range(R.choice([1,2,3,4])):
   cand=list({b for a in room for b in nb(a) if g[b]<0})
   if not cand:break
   i=R.choice(cand);g[i]=r;room.append(i)
  r+=1
 if r<3 or r>6:continue
 c=[R.randint(1,g.count(i))for i in range(r)];ans=solve(g,c)
 if len(ans)==1:
  for k in R.sample(range(r),r):
   old=c[k];c[k]=0
   if len(solve(g,c))!=1:c[k]=old
  if 0 not in c or sum(v!=0 for v in c)<1:continue
  levels.append(dict(g=g,c=c,solution=ans[0]))
 if len(levels)==4:break
assert len(levels)==4
print(json.dumps(levels))
