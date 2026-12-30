import json,random,subprocess,itertools,collections
rng=random.Random(463);cs=[]
for i in range(120):
 n=rng.randrange(1,12);p=list(range(1,n+1));rng.shuffle(p)
 edges=[[v,rng.choice(p[:j])]for j,v in enumerate(p)if j>0];rng.shuffle(edges)
 cs.append((n,edges,rng.choice(p)))
for n in [12,18,24]:
 for _ in range(15):
  p=list(range(1,n+1));rng.shuffle(p);E=[[v,rng.choice(p[:j])]for j,v in enumerate(p)if j>0];cs.append((n,E,rng.choice(p)))
cs += [(24,[[i,i+1]for i in range(1,24)],1),(24,[[1,i]for i in range(2,25)],1),(24,[[1,i]for i in range(2,25)],24),(1,[],1)]
bad=[(3,[[1,2],[2,1]],1),(4,[[1,2],[2,3],[3,1]],1),(3,[[1,1],[1,2]],1),(2,[],1),(3,[[1,2],[2,4]],1),(3,[[1,2],[2,3]],4)]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>{try{return m.solve(...a)}catch(e){return {error:e.message}}})))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs+bad).encode()))
def brute(nodes,edges,forced=None):
 best=999
 for z in range(len(nodes)+1):
  for c in itertools.combinations(nodes,z):
   c=set(c)
   if forced and ((forced[0] in c)!=forced[1]):continue
   if all(u in c or v in c for u,v in edges):return z
 return best
def match_count(adj,depth):
 matched={}
 def find(u,seen):
  for v in adj[u]:
   if v in seen:continue
   seen.add(v)
   if v not in matched or find(matched[v],seen):matched[v]=u;return True
  return False
 return sum(find(u,set()) for u in adj if depth[u]%2==0)
subtrees=0
for (n,E,root),r in zip(cs,out):
 adj={v:set()for v in range(1,n+1)}
 for a,b in E:adj[a].add(b);adj[b].add(a)
 parents={root:0};depth={root:0};order=[root]
 for u in order:
  for v in sorted(adj[u]):
   if v not in parents:parents[v]=u;depth[v]=depth[u]+1;order.append(v)
 assert r['order']==order and all(r['parent'][u]==parents[u] and r['depth'][u]==depth[u]for u in order)
 cset=set(r['cover']);assert len(cset)==r['size'] and all(u in cset or v in cset for u,v in E)
 # independent maximum bipartite matching cardinality (Kőnig equality) for all trees
 assert r['size']==match_count(adj,depth)
 if n<=11:assert r['size']==brute(list(adj),E)
 for u in order:
  children=sorted(v for v in adj[u]if parents.get(v)==u);assert r['children'][u]==children
  if n<=11:
   descendants=[u]
   for v in descendants:descendants += [x for x in adj[v] if parents.get(x)==v]
   ee=[(a,b)for a,b in E if a in descendants and b in descendants]
   assert r['yes'][u]==brute(descendants,ee,(u,True)) and r['no'][u]==brute(descendants,ee,(u,False));subtrees+=1
  if u==root:assert r['chosen'][u]==(r['yes'][u]<r['no'][u])
  else:assert r['chosen'][u]==(not r['chosen'][parents[u]] or r['yes'][u]<r['no'][u])
for r in out[len(cs):]:assert 'error' in r
print('PASS',len(cs),'tree covers independently via maximum bipartite matching, 121 small cases brute force,',subtrees,'forced-subtree DP states, exact witness/parent/depth/tie and 6 invalid trees')
