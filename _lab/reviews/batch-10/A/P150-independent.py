import sys,json,subprocess,itertools
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>{let p=m.generate(...l);return {p,s:m.solve(p)}})))"
rows=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
for row in rows:
 v=row['p'];n=v['n'];trees=set(v['trees']);R=v['rows'];C=v['cols']
 def adjacent(i,j):return abs(i%n-j%n)+abs(i//n-j//n)==1
 possible={i for i in range(n*n) if i not in trees and any(adjacent(i,j) for j in trees)}
 opts=[]
 for y,nn in enumerate(R):
  a=[]
  for positions in itertools.combinations([x for x in range(n) if y*n+x in possible],nn):
   if any(b-a==1 for a,b in zip(positions,positions[1:])):continue
   a.append(set(positions))
  opts.append(a)
 sols=[];tested=0
 def rec(y,prev,col,ten):
  global tested
  if y==n:
   assert col==C;tested+=1
   tents=sorted(ten)
   graph=csr_matrix([[int(adjacent(i,j)) for j in tents] for i in sorted(trees)])
   if all(maximum_bipartite_matching(graph,perm_type='column')>=0):sols.append(tents)
   return
  for a in opts[y]:
   if any(abs(x-z)<=1 for x in a for z in prev):continue
   c=[u+int(x in a) for x,u in enumerate(col)]
   if any(v>C[x] or v+n-y-1<C[x] for x,v in enumerate(c)):continue
   rec(y+1,a,c,ten|{y*n+x for x in a})
 rec(0,set(),[0]*n,set())
 assert sols==row['s'] and len(sols)==1
 print(n,'row options',list(map(len,opts)),'grid-count/spacing feasible',tested,'unique perfect matching tents',len(sols[0]))
