import json,subprocess,math,random,itertools
from reference import triangulations
def cost(P,edges):return sum(math.dist(P[i],P[j]) for i,j in edges)
def internal(n,e):i,j=e;return j-i>1 and (i,j)!=(0,n-1)
def all_diags(n,T):
 return {tuple(sorted(e)) for a in T for e in itertools.combinations(a,2) if internal(n,tuple(sorted(e)))}
def oracle(P):
 n=len(P);return min(cost(P,all_diags(n,T))for T in triangulations(0,n-1))
if __name__=='__main__':
 rng=random.Random(764);cases=[(n,rng.randrange(2**32)) for n in range(3,11)for _ in range(7)]
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(([n,s])=>{let P=m.seedPoly(n,s);return {P,...m.solve(P)}})))"
 r=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for q in r:
  P=q['P'];n=len(P);best=oracle(P)
  assert abs(q['cost']-best)<1e-7 and q['greedyCost']>=best-1e-7
  for key in ['opt','greedy']:
   edges=list(map(tuple,q[key]));assert len(edges)==len(set(edges))==n-3 and all(internal(n,e)for e in edges)
   assert all(not (i<x<j<y or x<i<y<j)for (i,j),(x,y) in itertools.combinations(edges,2))
   assert abs(cost(P,edges)-q['cost' if key=='opt' else 'greedyCost'])<1e-7
 print('PASS',len(r),'fresh strict convex polygons via Catalan triangle-shape enumeration up to n10 and exact diagonal cost witnesses')
