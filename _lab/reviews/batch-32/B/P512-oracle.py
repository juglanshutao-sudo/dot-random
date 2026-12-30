import random,json,subprocess,itertools,collections
rng=random.Random(512);cs=[]
for i in range(100):
 n=rng.randint(1,10);V=list(range(1,n+1));rng.shuffle(V);E=[[u,v]for j,u in enumerate(V)for v in V[j+1:]if rng.random()<rng.uniform(.1,.9)]
 if E:E.append(E[0])
 cs.append([n,E])
cs += [[12,[]],[12,[[u,v]for u in range(1,13)for v in range(u+1,13)]],[12,[[i,i+1]for i in range(1,12)]],[12,[[1,i]for i in range(2,13)]],[1,[]]]
bad=[[3,[[1,2],[2,3],[3,1]]],[2,[[1,1]]],[2,[[1,3]]],[0,[]]]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>{try{return m.solve(...a)}catch(e){return {error:e.message}}})))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs+bad).encode()))
for (n,E),r in zip(cs,out):
 edges=set(map(tuple,E));adj={u:{v for a,v in edges if a==u}for u in range(1,n+1)}
 assert set(map(tuple,r['edges']))==edges and len(r['edges'])==len(edges)
 order={v:i for i,v in enumerate(r['order'])};assert len(order)==n and all(order[u]<order[v]for u,v in edges)
 # independent cardinality matching via DP reachable masks of matched right nodes.
 masks={0};pref=[]
 for u in range(1,n+1):
  masks |= {m|(1<<(v-1))for m in masks for v in adj[u]if not(m&(1<<(v-1)))}
  pref.append(max(m.bit_count()for m in masks))
 optimum=pref[-1]
 assert r['count']==r['oracle']==n-optimum and len(r['matching'])==optimum
 match=list(map(tuple,r['matching']));assert len(set(u for u,v in match))==len(set(v for u,v in match))==optimum and set(match)<=edges
 flat=[v for p in r['paths']for v in p];assert sorted(flat)==list(range(1,n+1))
 assert len(r['paths'])==r['count']and {e for p in r['paths']for e in zip(p,p[1:])}==set(match)
 # independently count path-compatible masks via subset dynamic endpoint sets.
 N=1<<n;ends=[0]*N
 for i in range(n):ends[1<<i]=1<<i
 for mask in range(1,N):
  for u in range(1,n+1):
   if ends[mask]&(1<<(u-1)):
    for v in adj[u]:
     if not mask&(1<<(v-1)):ends[mask|(1<<(v-1))]|=1<<(v-1)
 assert r['pathMasks']==sum(e!=0 for e in ends)
 right={}
 for i,step in enumerate(r['trace']):
  assert step['left']==i+1 and bool(step['ok'])==(pref[i]>(pref[i-1]if i else 0))
  for c in step['changes']:
   assert c['old']==right.get(c['right'],0) and (c['newLeft'],c['right'])in edges
   right[c['right']]=c['newLeft']
  assert len(right)==step['matched']==pref[i]and len(set(right.values()))==len(right)
 assert {(u,v)for v,u in right.items()}==set(match)
for r in out[len(cs):]:assert 'error'in r
print('PASS',len(cs),'DAGs: independent reachable right-mask matching DP and prefix optimum, complete original-edge path witness/disjointness, all path-compatible masks by endpoint subset DP, augment trace and four invalid graph rejections')
