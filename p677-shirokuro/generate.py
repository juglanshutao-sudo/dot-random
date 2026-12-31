import itertools,random,json
r=random.Random(677);n=5
def path(a,b):
 x,y=divmod(a,n); u,v=divmod(b,n)
 if x==u:return set(range(min(a,b),max(a,b)+1))
 if y==v:return set(range(min(a,b),max(a,b)+1,n))
 return set()
out=[]
for _ in range(100000):
 b=r.sample(range(n*n),10);w=b[5:];b=b[:5];occupied=set(b+w);sol=[];ambiguity=0
 for perm in itertools.permutations(w):
  seen=set();ok=True
  for a,z in zip(b,perm):
   p=path(a,z)
   if not p or p&seen or (p-{a,z})&occupied:ok=False;break
   seen|=p
  if ok:sol.append(list(perm))
 if len(sol)==1:
  ambiguity=sum(bool(path(a,z)) and not ((path(a,z)-{a,z})&occupied) for a in b for z in w)-5
  if ambiguity>=2:out.append(dict(b=b,w=w,solution=sol[0],alternates=ambiguity))
 if len(out)==4:break
assert len(out)==4
open('levels.json','w').write(json.dumps(out))
print(out)
