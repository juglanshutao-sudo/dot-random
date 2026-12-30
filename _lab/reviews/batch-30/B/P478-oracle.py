import json,subprocess,random,collections
rng=random.Random(478);cs=[]
for i in range(180):
 n=rng.randrange(1,17);E=[[u,v]for u in range(1,n+1)for v in range(1,n+1)if rng.random()<rng.uniform(.05,.65)]
 if E and len(E)<256:E.append(E[0])
 cs.append([n,E,rng.randrange(1,n+1)])
cs += [[1,[],1],[16,[],1],[16,[[i,i+1]for i in range(1,16)],1],[16,[[u,v]for u in range(1,17)for v in range(1,17)],16],[5,[[2,1],[1,3],[3,4],[4,3],[5,4]],1]]
# Complete graph already hits 256-record boundary.
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>{try{return m.solve(...a)}catch(e){return {error:e.message}}})))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs).encode()))
def bfs(adj,root,skip=None):
 if root==skip:return set()
 seen={root};q=collections.deque([root])
 while q:
  u=q.popleft()
  for v in adj[u]:
   if v!=skip and v not in seen:seen.add(v);q.append(v)
 return seen
for (n,E,root),r in zip(cs,out):
 assert 'error' not in r,r
 adj={u:set()for u in range(1,n+1)};pred={u:set()for u in adj}
 for u,v in E:adj[u].add(v);pred[v].add(u)
 reachable=bfs(adj,root);assert r['reachable']==sorted(reachable)
 # Node dominates target exactly if removing node cuts all root->target paths.
 absence={u:bfs(adj,root,u)for u in reachable}
 dom={v:{u for u in reachable if v not in absence[u]}for v in reachable}
 for v in adj:
  expected=sorted(dom[v]) if v in dom else None
  assert r['sets'][v-1]==expected
  if v==root or v not in reachable:assert r['idom'][v-1] is None
  else:
   strict=dom[v]-{v};d=max(strict,key=lambda d:len(dom[d]));assert strict-{d}==dom[d]-{d}
   assert r['idom'][v-1]==d
 # Validate every actual synchronous intersection trace from initial reachable universe.
 D={v:({root}if v==root else set(reachable))for v in reachable}
 def snapshot(D):return [sorted(D[v])if v in D else None for v in adj]
 for i,t in enumerate(r['trace']):
  assert t==snapshot(D)
  nxt={root:{root}}
  for v in reachable-{root}:nxt[v]={v}|set.intersection(*(D[u]for u in pred[v]&reachable))
  if i+1==len(r['trace']):assert nxt==D
  else:assert nxt!=D
  D=nxt
 assert set(map(tuple,r['edges']))==set(map(tuple,E))
print('PASS',len(cs),'independent node-removal reachability dominator sets, immediate parent and every synchronous convergence trace, loops/cycles/unreachable/duplicate and complete 16-node graph boundary')
