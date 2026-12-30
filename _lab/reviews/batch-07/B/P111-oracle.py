import random,json,subprocess
rng=random.Random(72)
cases=[]
for w in [False,True]:
 for c in [False,True]:
  for k in range(20):
   n=rng.randrange(1,33);ops=[]
   for i in range(100):
    op=rng.choice(['union','find','toggle'])
    if op=='union':ops.append([op,rng.randrange(n),rng.randrange(n)])
    elif op=='find':ops.append([op,rng.randrange(n)])
    else:ops.append([op,rng.choice([True,False]),rng.choice([True,False])])
   cases.append([n,w,c,ops])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([n,w,c,ops])=>{let f=new M.Forest(n,w,c);return ops.map(([op,a,b])=>{let r=null;if(op==='toggle'){f.weighted=a;f.compress=b}else r=f[op](a,b);return{r,s:f.snapshot()}})})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (n,w,c,ops),out in zip(cases,o):
 groups=[{i}for i in range(n)];parent=list(range(n))
 def trace(i):
  path=[i]
  while parent[path[-1]]!=path[-1]:path.append(parent[path[-1]])
  root=path[-1];changes=[]
  if c:
   for x in path:
    if parent[x]!=root:changes.append(dict(node=x,from_=parent[x],to=root));parent[x]=root
  return dict(root=root,path=path,changes=[{'node':x['node'],'from':x['from_'],'to':x['to']}for x in changes])
 for (op,*args),z in zip(ops,out):
  if op=='toggle':w,c=args;r=None
  elif op=='find':r=trace(args[0])
  else:
   a,b=args;ra=trace(a);rb=trace(b);i,j=ra['root'],rb['root']
   if i==j:r=dict(merged=False,root=i,x=ra,y=rb,link=None)
   else:
    X=next(s for s in groups if a in s);Y=next(s for s in groups if b in s)
    if w and len(X)<len(Y):i,j=j,i
    parent[j]=i;groups.remove(X);groups.remove(Y);groups.append(X|Y)
    r=dict(merged=True,root=i,x=ra,y=rb,link=dict(node=j,to=i))
  assert r==z['r']
  sizes=[0]*n;depth=[]
  for i in range(n):
   x=i;d=0
   while parent[x]!=x:x=parent[x];d+=1;assert d<n
   depth.append(d);sizes[x]+=1
   assert next(g for g in groups if i in g)==next(g for g in groups if x in g)
  assert z['s']==dict(parent=parent,sizes=sizes,count=len(groups),maxDepth=max(depth))
print(len(cases),'random policy sequences,',sum(len(q[-1])for q in cases),'operations (weighted/compress toggles), explicit independent component sets and exact parent trace/size/depth')
