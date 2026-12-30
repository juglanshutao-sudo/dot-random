import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]);js="const M=require('./core');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let p=M.level(i);return [p,M.solve(p)]})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));out=[]
for P,sol in data:
 n=P['n'];g=P['givens'];full=(1<<n)-1;opts=[];ans=[]
 for i in range(n):
  opts.append([m for m in range(full+1) if all(x==-1 or x==(m>>j&1) for j,x in enumerate(g[i*n:(i+1)*n]))])
 def conn(v):
  N=n*n;allmask=(1<<N)-1;one=sum(x<<i for i,x in enumerate(v));L=sum(1<<(i*n) for i in range(n));R=L<<(n-1)
  for cells in (one,allmask^one):
   if not cells:return False
   seen=cells&-cells
   while True:
    q=seen|((((seen&~R)<<1)|((seen&~L)>>1)|(seen<<n)|(seen>>n))&cells)
    if q==seen:break
    seen=q
   if seen!=cells:return False
  return True
 def rec(rows):
  if len(rows)==n:
   v=[m>>j&1 for m in rows for j in range(n)]
   if conn(v):ans.append(v)
   return
  for m in opts[len(rows)]:
   if rows:
    black=m&rows[-1];white=(full^m)&(full^rows[-1])
    if (black&(black>>1)) or (white&(white>>1)):continue
   rec(rows+[m])
 rec([]);assert len(ans)==1 and ans==sol
 out.append(dict(n=n,givens=g,solution=ans[0]));print(n,'independent row-bitmask no 2x2 and final two-color connectivity unique')
print(json.dumps(out))
