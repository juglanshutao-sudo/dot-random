import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]);js="const M=require('./core');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let p=M.level(i);return [p,M.solve(p)]})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));out=[]
for P,sol in data:
 n=P['n'];rs=P['rows'];cs=P['cols'];opts=[]
 for t in rs:
  bits=[]
  for k in range(n+1):
   for subset in itertools.combinations(range(n),k):
    if sum(i+1 for i in subset)==t:bits.append(tuple(int(i in subset) for i in range(n)))
  opts.append(bits)
 ans=[]
 def rec(rows,remaining):
  i=len(rows)
  if i==n:
   if not any(remaining):ans.append([x for r in rows for x in r])
   return
  cap=sum(range(i+2,n+1))
  for a in opts[i]:
   b=[v-(i+1)*x for x,v in zip(a,remaining)]
   if all(0<=v<=cap for v in b):rec(rows+[a],b)
 rec([],cs[:]);assert len(ans)==1 and ans==sol
 out.append(dict(n=n,solution=ans[0],rows=rs,cols=cs));print(n,'independent residual-column pruning of weighted row subset choices unique')
print(json.dumps(out))
