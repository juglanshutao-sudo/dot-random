import random,json,subprocess
from reference import tree_path
rng=random.Random(6767);cases=[]
for z in range(55):
 n=rng.randint(1,40);order=[0]+rng.sample(range(1,n),n-1);p=[-1]*n
 for j in range(1,n):p[order[j]]=rng.choice(order[:j])
 a=[rng.randint(-10**6,10**6)for _ in range(n)]
 ops=[['q',rng.randrange(n),rng.randrange(n)]if j%3 else ['u',rng.randrange(n),rng.randint(-10**6,10**6)]for j in range(100)]
 cases.append([p,a,ops])
js="""const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(([p,a,ops])=>{let t=m.make(p,a),out=[];for(let [k,u,v] of ops){if(k==='u')t.update(u,v);else out.push({h:t.query(u,v),naive:t.naive(u,v)})}return {out,size:t.size,depth:t.depth,heavy:t.heavy,head:t.head,pos:t.pos,rev:t.rev}})))"""
rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout);cnt=0
for (p,a,ops),r in zip(cases,rs):
 n=len(a);adj=[[]for _ in a]
 for i in range(1,n):adj[i].append(p[i]);adj[p[i]].append(i)
 depth=[len(tree_path(adj,0,i))-1 for i in range(n)];assert depth==r['depth']
 size=[sum(i in tree_path(adj,0,j)for j in range(n))for i in range(n)];assert size==r['size']
 assert sorted(r['pos'])==list(range(n)) and all(r['rev'][pos]==i for i,pos in enumerate(r['pos']))
 for i in range(n):
  ch=[j for j in range(n)if p[j]==i]
  h=min(ch,key=lambda j:(-size[j],j))if ch else -1;assert r['heavy'][i]==h
  if h>=0:assert r['head'][i]==r['head'][h] and r['pos'][h]==r['pos'][i]+1
  for j in ch:
   if j!=h:assert r['head'][j]==j
 q=iter(r['out'])
 for op,u,v in ops:
  if op=='u':a[u]=v;continue
  z=next(q);P=tree_path(adj,u,v);assert z['naive']['path']==P
  ref=sum(a[x]for x in P);assert z['h']['sum']==z['naive']['sum']==ref
  x=[r['rev'][i]for l,h in z['h']['ranges']for i in range(l,h+1)];assert len(x)==len(P) and set(x)==set(P)
  cnt+=1
print('PASS',len(cases),'fresh trees',cnt,'path queries with mixed updates, independent BFS paths/descendants and HLD ranges')
