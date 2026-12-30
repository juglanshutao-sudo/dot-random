import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]).resolve()
js="const M=require('./core.js');console.log(JSON.stringify([0,1,2,3].map(i=>{let p=M.level(i);return {p,s:M.solve(p)}})))"
levels=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True))
out=[]
for l in levels:
 P=l['p'];n=P['n'];rg=P['regions'];ans=[]
 for cols in itertools.permutations(range(n)):
  if any(abs(a-b)<=1 for a,b in zip(cols,cols[1:])):continue
  xs=[i*n+c for i,c in enumerate(cols)]
  if len(set(rg[i] for i in xs))==n:ans.append(xs)
 assert len(ans)==1 and ans==l['s']
 for j in range(n):
  cells={i for i,k in enumerate(rg) if k==j};reach={next(iter(cells))}
  while 1:
   nxt=reach|{i for i in cells for a in reach if abs(i//n-a//n)+abs(i%n-a%n)==1}
   if nxt==reach:break
   reach=nxt
  assert reach==cells
 out.append({'n':n,'solution':ans[0]});print(n,'independent permutation uniqueness and connected regions')
print(json.dumps(out))
