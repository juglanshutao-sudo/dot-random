import json,subprocess,random
from reference import cut_ref
def cut(edges,S):return sum(w for u,v,w in edges if (u in S)!=(v in S))
def check(n,edges,r):
 best,_=cut_ref(n,edges);S=set(r['side']);assert 0<len(S)<n and cut(edges,S)==r['cost']==best
 # Verify each maximum-adjacency phase against original edge crossing sums; contractions independently as sets.
 clusters={frozenset([i])for i in range(n)}
 for p in r['phases']:
  used=set();remaining=clusters.copy();order=p['order']
  assert len(order)==len(clusters)
  for x in order:
   g=frozenset(x['nodes']);assert g in remaining
   c=lambda G:sum(w for u,v,w in edges if (u in G and v in used)or(v in G and u in used))
   assert c(g)==x['weight']==max(map(c,remaining))
   used|=g;remaining.remove(g)
  last=frozenset(order[-1]['nodes']);prev=frozenset(order[-2]['nodes']);assert frozenset(p['side'])==last and p['cost']==cut(edges,last)
  clusters.remove(last);clusters.remove(prev);clusters.add(last|prev)
 assert len(clusters)==1
if __name__=='__main__':
 rng=random.Random(654);cases=[[2,[]],[2,[[0,1,0]]],[14,[]],[14,[[i,j,1]for i in range(14)for j in range(i+1,14)]]]
 for _ in range(96):
  n=rng.randrange(2,15);p=rng.random();cases.append([n,[[i,j,rng.randrange(1001)]for i in range(n)for j in range(i+1,n)if rng.random()<p]])
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (n,edges),r in zip(cases,out):check(n,edges,r)
 print('PASS 100 random/boundary graphs exact exhaustive all partitions, witness and every max-adjacency selection/contracted cut phase independent original sums')
