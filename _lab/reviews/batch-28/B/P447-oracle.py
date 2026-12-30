import json,subprocess,itertools,random,math
rng=random.Random(447);cases=[]
for _ in range(100):
 n=rng.randint(1,8)
 perm=list(range(1,n+1));rng.shuffle(perm)
 edges=[(u,v) for i,u in enumerate(perm) for v in perm[i+1:] if rng.random()<.4]
 if rng.random()<.15:edges.append((perm[0],perm[0]))
 if edges and rng.random()<.15:edges.append(edges[0])
 cases.append((n,edges))
cases += [(1,[]),(4,[(1,2),(2,3),(3,1)]),(5,[]),(8,[])]
expected=[];inputs=[]
for n,edges in cases:
 orders=[]
 for seq in itertools.permutations(range(1,n+1)):
  loc={x:i for i,x in enumerate(seq)}
  if all(loc[u]<loc[v] for u,v in edges):orders.append(list(seq))
 ranks=sorted(set([1,(len(orders)+1)//2,len(orders)])) if orders else []
 expected.append((orders,ranks))
 inputs.append([n,edges,ranks])
code="""const m=require('./model.js');const cs=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(cs.map(([n,e,rs])=>{let r=m.count(n,e);return {total:r.total,unrank:rs.map(k=>m.unrank(r,BigInt(k))),edges:r.edges}}),(k,v)=>typeof v==='bigint'?v.toString():v))"""
z=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(inputs).encode()))
for ((n,edges),(orders,ranks),r) in zip(cases,expected,z):
 assert set(map(tuple,r['edges']))==set(edges) and len(r['edges'])==len(set(edges))
 assert int(r['total'])==len(orders)
 for rank,result in zip(ranks,r['unrank']):
  order=orders[rank-1];assert result['order']==order
  for i,s in enumerate(result['steps']):
   assert s['prefix']==order[:i] and s['chosen']==order[i]
   possible=[v for v in orders if v[:i]==order[:i]]
   choices={c['node']:int(c['ways']) for c in s['choices']}
   for node,w in choices.items():assert w==sum(v[i]==node for v in possible)
   assert int(s['remainingRank'])==[v for v in possible if v[i]==order[i]].index(order)+1
   assert sum(choices.values())==len(possible)
# Maximum-size empty DAG: counts and rank/unrank checked via factoradic.
rank=math.factorial(18)//2+12345
code2="""const m=require('./model.js');let r=m.count(18,[]);console.log(JSON.stringify({n:r.total.toString(),a:m.unrank(r,BigInt(process.argv[1])).order}));"""
r=json.loads(subprocess.check_output(['node','-e',code2,str(rank)]))
assert int(r['n'])==math.factorial(18)
l=list(range(1,19));out=[];q=rank-1
for i in range(17,-1,-1):
 k,q=divmod(q,math.factorial(i));out.append(l.pop(k))
assert out==r['a']
print('PASS 104 exhaustive permutation DAG/cycle/duplicate/self-loop instances, exact counts, rank/witness and branch completions; n=18 factorial rank boundary')
