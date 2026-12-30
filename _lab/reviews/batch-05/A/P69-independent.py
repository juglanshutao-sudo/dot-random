import sys,json,subprocess,random
from pathlib import Path
p=Path(sys.argv[1])
def click(b,n,i):
 b=list(b);r,c=divmod(i,n)
 for j in range(n*n):
  if abs(r-j//n)+abs(c-j%n)<=1:b[j]^=1
 return b
def solutions(b,n):
 sols=[]
 for first in range(1<<n):
  a=list(b);moves=[]
  for j in range(n):
   if first>>j&1:a=click(a,n,j);moves.append(j)
  for row in range(1,n):
   for j in range(n):
    if a[(row-1)*n+j]:
     i=row*n+j;a=click(a,n,i);moves.append(i)
  if not any(a):sols.append(moves)
 return sols
cases=[]
r=random.Random(892)
for n in range(3,7):
 for _ in range(40):
  b=[0]*(n*n)
  for i in range(n*n):
   if r.random()<.49:b=click(b,n,i)
  cases.append((b,n))
 for _ in range(20):cases.append(([r.randrange(2) for _ in range(n*n)],n))
code="const m=require(process.argv[1]);let cases=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify({levels:m.levels.map((l,i)=>[m.level(i),l.n,m.solve(m.level(i),l.n)]),out:cases.map(([b,n])=>m.solve(b,n))}))"
data=json.loads(subprocess.check_output(['node','-e',code,str((p/'core.js').resolve())],input=json.dumps(cases).encode()))
for idx,(b,n,state) in enumerate(data['levels']+[[b,n,s] for (b,n),s in zip(cases,data['out'])]):
 sols=solutions(b,n)
 if not sols:assert state is None;continue
 assert state and state['moves'] in sols and len(state['moves'])==min(map(len,sols))
 assert state['solutions']==len(sols)==2**(n*n-state['rank'])
 if idx<4:print(f'Level {idx+1}: N={n}, solutions={len(sols)}, minimum={len(state["moves"])}')
print(f'{len(cases)+4} boards independently solved by first-row exhaustive chasing; including unsolvable random states')
