import itertools,random,collections,json
R=random.Random(581);N=4
D=[(0,-1),(1,0),(0,1),(-1,0)]
def rays(k,clues):
 x,y=k%4,k//4;out=[]
 for dx,dy in D:
  a=[];u,v=x+dx,y+dy
  while 0<=u<4 and 0<=v<4 and v*4+u not in clues:a.append(v*4+u);u+=dx;v+=dy
  out.append(a)
 return out
def allsol(clues):
 opts=[]
 for k in clues:
  rr=rays(k,clues);opt=[]
  for a in itertools.product(*(range(len(t)+1)for t in rr)):
   if not sum(a):continue
   s={x for r,n in zip(rr,a)for x in r[:n]}
   opt.append((a,s))
  opts.append(opt)
 answers=collections.defaultdict(list)
 def rec(i,s,t):
  if i==len(clues):
   if len(s)==16-len(clues):answers[tuple(map(sum,t))].append(t[:])
   return
  for a,v in opts[i]:
   if not s&v:rec(i+1,s|v,t+[a])
 rec(0,set(),[])
 return answers
levels=[]
for _ in range(500):
 clues=sorted(R.sample(range(16),R.choice([3,4,5])))
 ans=allsol(clues)
 for k,v in ans.items():
  if len(v)==1 and max(k)>=3 and len(set(k))>=2:
   level=dict(clues=clues,counts=list(k),solution=[list(t)for t in v[0]])
   if level not in levels:levels.append(level);break
 if len(levels)==4:break
assert len(levels)==4
print(json.dumps(levels))
